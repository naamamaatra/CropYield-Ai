# Installation Guide - Crop Yield Prediction System

## Quick Start

This guide will help you set up the Crop Yield Prediction System on your computer.

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: 2GB minimum
- **Disk Space**: 500MB
- **OS**: Windows, macOS, or Linux

## Step-by-Step Installation

### 1. Download and Extract Files

1. Extract the provided ZIP file to your desired location
2. Open a terminal/command prompt
3. Navigate to the project directory:
   ```bash
   cd Crop_Yield_Prediction_System
   ```

### 2. Create Virtual Environment (Optional but Recommended)

A virtual environment keeps your project dependencies isolated.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Flask-2.3.2 numpy-1.24.3 pandas-2.0.2 scikit-learn-1.2.2 ...
```

### 4. Train the Machine Learning Model

```bash
python train_model.py
```

**Expected Output:**
```
Dataset loaded successfully!
Dataset shape: (50, 8)

=================================================
MODEL PERFORMANCE METRICS
=================================================

Training Metrics:
  - Mean Squared Error (MSE): 0.1234
  - Root Mean Squared Error (RMSE): 0.3512
  - Mean Absolute Error (MAE): 0.2456
  - R² Score: 0.9234

Testing Metrics:
  - Mean Squared Error (MSE): 0.1456
  - Root Mean Squared Error (RMSE): 0.3815
  - Mean Absolute Error (MAE): 0.2678
  - R² Score: 0.9156

✓ Model saved successfully as 'crop_model.pkl'
✓ Visualization saved as 'static/images/model_performance.png'

==================================================
Model training completed successfully!
==================================================
```

### 5. Run the Application

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### 6. Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

You should see the Crop Yield Prediction System login page.

## First Time Setup

### Create an Admin Account

1. Click "Register here" on the login page
2. Create an account with any credentials:
   - Username: `admin`
   - Email: `admin@example.com`
   - Password: `admin123` (change in production!)
3. Click "Create Account"
4. Manually set is_admin to 1 in database (optional for basic testing)

### Make Your First Prediction

1. Login with your credentials
2. Click "Make Prediction"
3. Fill in sample data:
   - Crop Type: `Wheat`
   - Soil Type: `Loamy`
   - Rainfall: `850` mm
   - Temperature: `28` °C
   - Humidity: `70` %
   - Fertilizer: `120` kg
   - Pesticide: `30` kg
   - Area: `2.5` hectares
   - Irrigation: `3`
4. Click "Predict Yield"
5. View your predicted crop yield!

## Project Files Explained

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application and routes |
| `train_model.py` | Machine learning model training script |
| `requirements.txt` | Python package dependencies |
| `database.db` | SQLite database (created automatically) |
| `crop_model.pkl` | Trained ML model (created after training) |
| `dataset/crop_yield.csv` | Training dataset |
| `templates/` | HTML page templates |
| `static/` | CSS, JavaScript, and images |
| `README.md` | Comprehensive documentation |

## Common Issues and Solutions

### Issue 1: Python command not found

**Windows:**
```bash
# Use python3 instead
python3 app.py
```

**macOS/Linux:**
```bash
# Make sure Python 3 is installed
python3 --version
```

### Issue 2: pip command not found

```bash
# Use pip3
pip3 install -r requirements.txt
```

### Issue 3: Port 5000 already in use

Edit `app.py` and change the port:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change 5000 to 5001
```

### Issue 4: Module not found error

Make sure you're in the correct directory and virtual environment is activated:
```bash
# Check your location
pwd  # or cd on Windows

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### Issue 5: Permission denied error

```bash
# macOS/Linux - Make files executable
chmod +x app.py
chmod +x train_model.py
```

## Testing the Application

### Test 1: Database Creation

Check if `database.db` is created in the project directory.

### Test 2: User Registration

1. Go to `/register`
2. Create a new account
3. Check if account is created successfully

### Test 3: User Login

1. Go to `/login`
2. Login with your created account
3. You should see the dashboard

### Test 4: Make a Prediction

1. Go to `/predict`
2. Fill the form with test data
3. Click "Predict Yield"
4. You should see a prediction result

### Test 5: View Prediction History

1. Go to `/history`
2. All your predictions should be listed
3. Test the search functionality

## Customizing the Application

### Change Database

To use MySQL instead of SQLite, modify `app.py`:

```python
# Replace SQLite connection with MySQL
import MySQLdb
DATABASE = 'mysql://user:password@localhost/dbname'
```

### Add More Features

1. Modify `app.py` to add new routes
2. Create new templates in `templates/` folder
3. Add CSS styles in `static/css/`
4. Add JavaScript in `static/js/`

### Retrain Model with New Data

1. Add your data to `dataset/crop_yield.csv`
2. Run `python train_model.py`
3. Restart the Flask application

## Production Deployment

For deploying to production:

1. **Disable Debug Mode**:
   ```python
   app.run(debug=False)
   ```

2. **Change Secret Key**:
   ```python
   app.secret_key = 'your_very_secret_key_change_this'
   ```

3. **Use Production Server** (Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

4. **Use HTTPS** (recommended for production)

5. **Set up database backups**

## Getting Help

1. Check the README.md file
2. Review the code comments
3. Check Flask documentation: https://flask.palletsprojects.com/
4. Check scikit-learn documentation: https://scikit-learn.org/

## Next Steps

After successful installation:

1. Explore the application features
2. Add your own agricultural data
3. Retrain the model with your data
4. Customize the UI to your preferences
5. Consider deploying to a server

---

**Need Help?** Check the troubleshooting section in README.md
