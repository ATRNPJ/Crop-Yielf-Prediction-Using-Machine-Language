# ============================================================
# Crop Yield Prediction using Machine Learning
# Train and Compare Multiple Regression Models
# ============================================================

# ==========================
# Import Libraries
# ==========================

import pandas as pd
import numpy as np
import pickle

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================
# Load Dataset
# ==========================

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv("data/processed/cleaned_crop_yield.csv")

# ==========================
# Drop Unnecessary Columns
# ==========================

if "Unnamed: 0" in df.columns:
    df.drop("Unnamed: 0", axis=1, inplace=True)

# ==========================
# Encode Categorical Columns
# ==========================

print("\nEncoding categorical columns...")

label_encoders = {}

categorical_columns = ["Area", "Item"]

for column in categorical_columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])
    label_encoders[column] = encoder

# ==========================
# Features and Target
# ==========================

X = df.drop("hg/ha_yield", axis=1)
y = df["hg/ha_yield"]

# ==========================
# Train-Test Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples :", X_train.shape[0])
print("Testing Samples  :", X_test.shape[0])

# ==========================
# Feature Scaling
# (Needed mainly for KNN)
# ==========================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==========================
# Dictionary to Store Results
# ==========================

results = {}

# ============================================================
# Linear Regression
# ============================================================

print("\nTraining Linear Regression...")

lr_model = LinearRegression()

lr_model.fit(X_train, y_train)

lr_prediction = lr_model.predict(X_test)

results["Linear Regression"] = {

    "Model": lr_model,

    "MAE": mean_absolute_error(y_test, lr_prediction),

    "MSE": mean_squared_error(y_test, lr_prediction),

    "RMSE": np.sqrt(mean_squared_error(y_test, lr_prediction)),

    "R2": r2_score(y_test, lr_prediction)

}

# ============================================================
# KNN Regression
# ============================================================

print("Training KNN Regression...")

knn_model = KNeighborsRegressor(n_neighbors=5)

knn_model.fit(X_train_scaled, y_train)

knn_prediction = knn_model.predict(X_test_scaled)

results["KNN"] = {

    "Model": knn_model,

    "MAE": mean_absolute_error(y_test, knn_prediction),

    "MSE": mean_squared_error(y_test, knn_prediction),

    "RMSE": np.sqrt(mean_squared_error(y_test, knn_prediction)),

    "R2": r2_score(y_test, knn_prediction)

}

# ============================================================
# Decision Tree Regression
# ============================================================

print("Training Decision Tree...")

dt_model = DecisionTreeRegressor(random_state=42)

dt_model.fit(X_train, y_train)

dt_prediction = dt_model.predict(X_test)

results["Decision Tree"] = {

    "Model": dt_model,

    "MAE": mean_absolute_error(y_test, dt_prediction),

    "MSE": mean_squared_error(y_test, dt_prediction),

    "RMSE": np.sqrt(mean_squared_error(y_test, dt_prediction)),

    "R2": r2_score(y_test, dt_prediction)

}

# ============================================================
# Compare Models
# ============================================================

print("\n")
print("=" * 70)
print("MODEL COMPARISON")
print("=" * 70)

comparison = pd.DataFrame(results).T

comparison = comparison.drop("Model", axis=1)

print(comparison)

# ============================================================
# Select Best Model
# ============================================================

# Select KNN model for deployment

best_model_name = "KNN"
best_model = knn_model

print("\nSelected Model for Flask :", best_model_name)

# ============================================================
# Save Best Model
# ============================================================

with open("models/best_model.pkl", "wb") as file:
    pickle.dump(best_model, file)

with open("models/label_encoders.pkl", "wb") as file:
    pickle.dump(label_encoders, file)

with open("models/scaler.pkl", "wb") as file:
    pickle.dump(scaler, file)

print("\nModel Saved Successfully!")

print("Location : models/best_model.pkl")

print("=" * 70)