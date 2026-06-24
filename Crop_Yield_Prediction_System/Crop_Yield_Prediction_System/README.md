# 🌾 Crop Yield Prediction System

A Machine Learning-based web application that predicts crop yield using Linear Regression based on environmental and agricultural factors.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Dataset](#dataset)
- [Model Details](#model-details)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

The Crop Yield Prediction System uses **Linear Regression** to predict crop yield based on:
- **Environmental Factors**: Rainfall, Temperature, Humidity
- **Agricultural Factors**: Fertilizer, Pesticide, Area Cultivated, Irrigation Level
- **Crop Information**: Soil Type, Crop Type

This application helps farmers make informed decisions about crop production planning.

## ✨ Features

- **User Authentication**: Secure login and registration
- **Real-time Predictions**: Instant crop yield predictions based on input factors
- **Prediction History**: Track all previous predictions
- **Dashboard Analytics**: View statistics and trends
- **Admin Panel**: Monitor system usage and statistics
- **Responsive Design**: Works on desktop and mobile devices
- **Database Integration**: SQLite for data persistence
- **Model Persistence**: Trained model saved for quick predictions

## 🛠 Technology Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **scikit-learn** - Machine Learning library
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **joblib** - Model serialization

### Frontend
- **HTML5**
- **CSS3**
- **JavaScript (Vanilla)**

### Database
- **SQLite3**

## 📁 Project Structure

```
Crop_Yield_Prediction_System/
├── app.py                          # Main Flask application
├── train_model.py                  # Model training script
├── requirements.txt                # Python dependencies
├── database.db                     # SQLite database
├── crop_model.pkl                  # Trained model
│
├── dataset/
│   └── crop_yield.csv             # Training dataset
│
├── templates/
│   ├── login.html                 # User login page
│   ├── register.html              # User registration page
│   ├── dashboard.html             # User dashboard
│   ├── predict.html               # Prediction form page
│   ├── history.html               # Prediction history
│   └── admin_dashboard.html       # Admin dashboard
│
├── static/
│   ├── css/
│   │   └── style.css              # Main stylesheet
│   ├── js/
│   │   └── main.js                # JavaScript utilities
│   └── images/                    # Image assets
│
└── README.md                       # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone/Extract the Project

```bash
# Navigate to the project directory
cd Crop_Yield_Prediction_System
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Train the Model

```bash
python train_model.py
```

This will:
- Load the dataset from `dataset/crop_yield.csv`
- Train a Linear Regression model
- Save the model as `crop_model.pkl`
- Display performance metrics

### Step 5: Run the Application

```bash
python app.py
```

The application will start at `http://localhost:5000`

### Step 6: Access the Application

- **User Interface**: http://localhost:5000
- **Login Page**: http://localhost:5000/login
- **Register**: http://localhost:5000/register

## 📊 Usage

### 1. Register a New Account

- Click "Register here" on the login page
- Enter username, email, and password
- Submit the form

### 2. Login

- Enter your credentials
- Click "Sign In"

### 3. Make a Prediction

- Navigate to "Make Prediction"
- Fill in the agricultural and environmental factors:
  - Crop Type (optional)
  - Soil Type (required)
  - Rainfall in mm (required)
  - Temperature in °C (required)
  - Humidity in % (required)
  - Fertilizer used in kg (required)
  - Pesticide used in kg (required)
  - Area cultivated in hectares (required)
  - Irrigation Level (1-5) (required)
- Click "Predict Yield"
- View the predicted crop yield in tons/hectare

### 4. View Prediction History

- Navigate to "History"
- View all your predictions in a table
- Use the search box to filter predictions
- See statistics summary

### 5. Dashboard

- View your prediction statistics
- See recent predictions
- Access quick action buttons

## 📈 Dataset

### Dataset Format

The dataset should be in CSV format with the following columns:

```csv
Rainfall,Temperature,Humidity,Fertilizer,Pesticide,Area,Irrigation,Yield
850,28,70,120,30,2.5,3,5.8
920,30,68,140,35,3.0,4,6.4
...
```

### Sample Data

The project includes `dataset/crop_yield.csv` with 50 sample records for demonstration.

### Adding More Data

To train with your own data:

1. Prepare your CSV file with the required columns
2. Place it in the `dataset/` directory
3. Update the filename in `train_model.py` if needed
4. Run `python train_model.py` to retrain the model

## 🤖 Model Details

### Algorithm: Linear Regression

Linear Regression is ideal for this problem because:
- Crop yield is a continuous numerical value
- The relationship between features and yield is approximately linear
- It's simple, interpretable, and fast
- Provides reasonable accuracy for this agricultural application

### Model Training

**Training Script**: `train_model.py`

**Features Used**:
1. Rainfall (mm)
2. Temperature (°C)
3. Humidity (%)
4. Fertilizer (kg)
5. Pesticide (kg)
6. Area (hectares)
7. Irrigation Level (1-5)

**Training/Test Split**: 80% training, 20% testing

### Model Performance Metrics

The training script displays:
- **MSE**: Mean Squared Error
- **RMSE**: Root Mean Squared Error
- **MAE**: Mean Absolute Error
- **R² Score**: Coefficient of determination

Example output:
```
Training Metrics:
  - R² Score: 0.9234

Testing Metrics:
  - R² Score: 0.9156
```

### Making Predictions

The trained model is saved as `crop_model.pkl` and loaded automatically when the application starts.

## 🔌 API Endpoints

### Authentication

```
POST /login
- Request: {username, password}
- Response: {success, message}

POST /register
- Request: {username, email, password}
- Response: {success, message}

GET /logout
- Clears session
```

### Predictions

```
POST /predict
- Request: {rainfall, temperature, humidity, soil_type, fertilizer, pesticide, area, irrigation, crop_type}
- Response: {success, predicted_yield, message}

GET /api/predictions
- Response: {success, predictions: []}
```

### Pages

```
GET /                   - Redirects to dashboard/login
GET /dashboard          - User dashboard
GET /predict            - Prediction form
GET /history            - Prediction history
GET /admin/dashboard    - Admin panel
```

## 📸 Screenshots

The application includes the following pages:

1. **Login Page** - User authentication
2. **Register Page** - New user account creation
3. **Dashboard** - Main dashboard with statistics
4. **Prediction Form** - Data input for yield prediction
5. **History** - View all predictions with statistics
6. **Admin Dashboard** - System statistics (for admin users)

## 🔮 Future Enhancements

- [ ] Weather API integration for real-time data
- [ ] Satellite image analysis for crop monitoring
- [ ] Mobile application (iOS/Android)
- [ ] Multi-crop yield prediction comparison
- [ ] AI-based fertilizer and pesticide recommendations
- [ ] Data visualization with charts and graphs
- [ ] Export predictions to PDF/Excel
- [ ] Email notifications for predictions
- [ ] Advanced statistical analysis
- [ ] Crop disease detection
- [ ] Yield forecasting for future months
- [ ] Integration with IoT sensors

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Solution**: Install scikit-learn
```bash
pip install scikit-learn
```

### Issue: "Database is locked"

**Solution**: 
- Close all instances of the application
- Delete `database.db`
- Run the application again (it will create a new database)

### Issue: "crop_model.pkl not found"

**Solution**: Train the model first
```bash
python train_model.py
```

### Issue: Port 5000 is already in use

**Solution**: Change the port in `app.py`
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Issue: Form not submitting

**Solution**:
- Check browser console for JavaScript errors (F12)
- Ensure all required fields are filled
- Check if the Flask server is running

## 📝 Configuration

### Change Secret Key

For production, change the secret key in `app.py`:

```python
app.secret_key = 'your_new_secret_key_here'
```

### Enable Debug Mode

Debug mode is enabled by default. For production, disable it:

```python
app.run(debug=False)
```

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Author

Created as an MCA Capstone Project

## 📧 Support

For issues or questions, please refer to the troubleshooting section above or review the code comments.

---

**Last Updated**: 2024
**Version**: 1.0.0
