import os
import pickle
import numpy as np
import pandas as pd
from pathlib import Path
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime
import joblib

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / 'database.db'
MODEL_PATH = BASE_DIR / 'crop_model.pkl'
DATASET_PATH = BASE_DIR / 'dataset' / 'crop_yield.csv'

# Initialize database
def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL,
                  email TEXT UNIQUE NOT NULL,
                  is_admin INTEGER DEFAULT 0,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Predictions table
    c.execute('''CREATE TABLE IF NOT EXISTS predictions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER NOT NULL,
                  rainfall REAL NOT NULL,
                  temperature REAL NOT NULL,
                  humidity REAL NOT NULL,
                  soil_type TEXT NOT NULL,
                  fertilizer REAL NOT NULL,
                  pesticide REAL NOT NULL,
                  area REAL NOT NULL,
                  irrigation TEXT NOT NULL,
                  crop_type TEXT,
                  predicted_yield REAL NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()

# Load or train the model
def load_or_train_model():
    if MODEL_PATH.exists():
        try:
            model = joblib.load(MODEL_PATH)
            return model
        except:
            pass
    
    # Train model if not exists
    from sklearn.linear_model import LinearRegression
    
    if DATASET_PATH.exists():
        df = pd.read_csv(DATASET_PATH)
        
        # Select features for training
        feature_cols = ['Rainfall', 'Temperature', 'Humidity', 'Fertilizer', 'Pesticide', 'Area', 'Irrigation']
        X = df[feature_cols]
        y = df['Yield']
        
        model = LinearRegression()
        model.fit(X, y)
        
        joblib.dump(model, MODEL_PATH)
        return model
    
    return None

model = load_or_train_model()

# Database helper functions
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def execute_db(query, params=()):
    conn = get_db()
    c = conn.cursor()
    c.execute(query, params)
    conn.commit()
    conn.close()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not username or not email or not password:
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        try:
            hashed_password = generate_password_hash(password)
            execute_db('''INSERT INTO users (username, email, password)
                         VALUES (?, ?, ?)''',
                      (username, email, hashed_password))
            return jsonify({'success': True, 'message': 'Registration successful!'}), 201
        except sqlite3.IntegrityError:
            return jsonify({'success': False, 'message': 'Username or email already exists'}), 400
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = query_db('SELECT * FROM users WHERE username = ?', (username,), one=True)
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['is_admin'] = user['is_admin']
            return jsonify({'success': True, 'message': 'Login successful!'}), 200
        
        return jsonify({'success': False, 'message': 'Invalid username or password'}), 401
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    predictions = query_db('''SELECT * FROM predictions 
                             WHERE user_id = ?
                             ORDER BY created_at DESC
                             LIMIT 10''', (user_id,))
    
    stats = query_db('''SELECT COUNT(*) as total_predictions,
                              AVG(predicted_yield) as avg_yield,
                              MAX(predicted_yield) as max_yield,
                              MIN(predicted_yield) as min_yield
                       FROM predictions
                       WHERE user_id = ?''', (user_id,), one=True)
    
    return render_template('dashboard.html', 
                         predictions=predictions,
                         stats=dict(stats) if stats else {})

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        data = request.get_json()
        
        try:
            # Prepare features for prediction
            features = np.array([[
                float(data['rainfall']),
                float(data['temperature']),
                float(data['humidity']),
                float(data['fertilizer']),
                float(data['pesticide']),
                float(data['area']),
                float(data['irrigation'])
            ]])
            
            if model is None:
                return jsonify({'success': False, 'message': 'Model not trained yet'}), 500
            
            # Make prediction
            predicted_yield = model.predict(features)[0]
            
            # Save prediction to database
            execute_db('''INSERT INTO predictions 
                         (user_id, rainfall, temperature, humidity, soil_type,
                          fertilizer, pesticide, area, irrigation, crop_type, predicted_yield)
                         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                      (session['user_id'], data['rainfall'], data['temperature'],
                       data['humidity'], data['soil_type'], data['fertilizer'],
                       data['pesticide'], data['area'], data['irrigation'],
                       data.get('crop_type', ''), predicted_yield))
            
            return jsonify({
                'success': True,
                'predicted_yield': round(predicted_yield, 2),
                'message': f'Predicted yield: {round(predicted_yield, 2)} tons/hectare'
            }), 200
        
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 400
    
    return render_template('predict.html')

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    predictions = query_db('''SELECT * FROM predictions 
                             WHERE user_id = ?
                             ORDER BY created_at DESC''',
                          (session['user_id'],))
    
    return render_template('history.html', predictions=predictions)

@app.route('/history/data', methods=['GET'])
def history_data():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    predictions = query_db('''SELECT * FROM predictions 
                             WHERE user_id = ?
                             ORDER BY created_at DESC''',
                          (session['user_id'],))

    return jsonify([dict(prediction) for prediction in predictions]), 200

@app.route('/dashboard/data', methods=['GET'])
def dashboard_data():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    user_id = session['user_id']
    username = session.get('username')
    
    predictions = query_db('''SELECT * FROM predictions 
                             WHERE user_id = ?
                             ORDER BY created_at DESC
                             LIMIT 10''', (user_id,))
    
    stats = query_db('''SELECT COUNT(*) as total_predictions,
                               AVG(predicted_yield) as avg_yield,
                               MAX(predicted_yield) as max_yield,
                               MIN(predicted_yield) as min_yield
                        FROM predictions
                        WHERE user_id = ?''', (user_id,), one=True)
    
    return jsonify({
        'success': True,
        'username': username,
        'predictions': [dict(p) for p in predictions],
        'stats': dict(stats) if stats else {}
    }), 200

@app.route('/history/clear', methods=['POST'])
def clear_history():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    execute_db('DELETE FROM predictions WHERE user_id = ?', (session['user_id'],))
    return jsonify({'success': True, 'message': 'Prediction history cleared successfully'}), 200

@app.route('/history/delete/<int:pred_id>', methods=['POST'])
def delete_prediction(pred_id):
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    pred = query_db('SELECT user_id FROM predictions WHERE id = ?', (pred_id,), one=True)
    if not pred:
        return jsonify({'success': False, 'message': 'Prediction not found'}), 404
    
    if pred['user_id'] != session['user_id'] and not session.get('is_admin'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    execute_db('DELETE FROM predictions WHERE id = ?', (pred_id,))
    return jsonify({'success': True, 'message': 'Prediction deleted successfully'}), 200

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    total_users = query_db('SELECT COUNT(*) as count FROM users')[0]['count']
    total_predictions = query_db('SELECT COUNT(*) as count FROM predictions')[0]['count']
    
    return render_template('admin_dashboard.html',
                         total_users=total_users,
                         total_predictions=total_predictions)

@app.route('/api/predictions', methods=['GET'])
def api_predictions():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    predictions = query_db('''SELECT * FROM predictions 
                             WHERE user_id = ?
                             ORDER BY created_at DESC''',
                          (session['user_id'],))
    
    return jsonify({
        'success': True,
        'predictions': [dict(p) for p in predictions]
    }), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
