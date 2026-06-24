import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import matplotlib.pyplot as plt

# Resolve paths relative to this script so runs are stable from any working directory.
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / 'dataset' / 'crop_yield.csv'
MODEL_PATH = BASE_DIR / 'crop_model.pkl'
PLOT_PATH = BASE_DIR / 'static' / 'images' / 'model_performance.png'

# Load the dataset
df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully!")
print(f"Dataset shape: {df.shape}")
print(f"\nFirst few rows:\n{df.head()}")

# Select features and target
feature_cols = ['Rainfall', 'Temperature', 'Humidity', 'Fertilizer', 'Pesticide', 'Area', 'Irrigation']
X = df[feature_cols]
y = df['Yield']

# Check for missing values
print(f"\nMissing values:\n{df.isnull().sum()}")

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set size: {X_train.shape[0]}")
print(f"Testing set size: {X_test.shape[0]}")

# Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

# Calculate metrics
train_mse = mean_squared_error(y_train, y_pred_train)
test_mse = mean_squared_error(y_test, y_pred_test)
train_rmse = np.sqrt(train_mse)
test_rmse = np.sqrt(test_mse)
train_mae = mean_absolute_error(y_train, y_pred_train)
test_mae = mean_absolute_error(y_test, y_pred_test)
train_r2 = r2_score(y_train, y_pred_train)
test_r2 = r2_score(y_test, y_pred_test)

print("\n" + "="*50)
print("MODEL PERFORMANCE METRICS")
print("="*50)
print(f"\nTraining Metrics:")
print(f"  - Mean Squared Error (MSE): {train_mse:.4f}")
print(f"  - Root Mean Squared Error (RMSE): {train_rmse:.4f}")
print(f"  - Mean Absolute Error (MAE): {train_mae:.4f}")
print(f"  - R² Score: {train_r2:.4f}")

print(f"\nTesting Metrics:")
print(f"  - Mean Squared Error (MSE): {test_mse:.4f}")
print(f"  - Root Mean Squared Error (RMSE): {test_rmse:.4f}")
print(f"  - Mean Absolute Error (MAE): {test_mae:.4f}")
print(f"  - R² Score: {test_r2:.4f}")

# Feature coefficients
print(f"\nFeature Coefficients:")
for feature, coef in zip(feature_cols, model.coef_):
    print(f"  - {feature}: {coef:.4f}")
print(f"\nIntercept: {model.intercept_:.4f}")

# Save the model
joblib.dump(model, MODEL_PATH)
print("\n✓ Model saved successfully as 'crop_model.pkl'")

# Create visualizations
plt.figure(figsize=(12, 5))

# Plot 1: Actual vs Predicted (Training)
plt.subplot(1, 2, 1)
plt.scatter(y_train, y_pred_train, alpha=0.5, color='blue')
plt.plot([y_train.min(), y_train.max()], [y_train.min(), y_train.max()], 'r--', lw=2)
plt.xlabel('Actual Yield (Training)')
plt.ylabel('Predicted Yield (Training)')
plt.title('Training: Actual vs Predicted Yield')
plt.grid(True)

# Plot 2: Actual vs Predicted (Testing)
plt.subplot(1, 2, 2)
plt.scatter(y_test, y_pred_test, alpha=0.5, color='green')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Yield (Testing)')
plt.ylabel('Predicted Yield (Testing)')
plt.title('Testing: Actual vs Predicted Yield')
plt.grid(True)

plt.tight_layout()
PLOT_PATH.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(PLOT_PATH, dpi=100, bbox_inches='tight')
print("✓ Visualization saved as 'static/images/model_performance.png'")

print("\n" + "="*50)
print("Model training completed successfully!")
print("="*50)
