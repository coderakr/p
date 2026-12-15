# Predict the price of the Uber ride from a given pickup point to the agreed drop-off location.
# Perform following tasks:
# 1. Pre-process the dataset.
# 2. Identify outliers.
# 3. Check the correlation.
# 4. Implement linear regression and random forest regression models.
# 5. Evaluate the models and compare their respective scores like R2, RMSE, etc.
# Dataset link: https://www.kaggle.com/datasets/yasserh/uber-fares-dataset


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

# 1. Read and preprocess the dataset
df = pd.read_csv("data.csv")

df = df.drop(["Unnamed: 0", "key", "pickup_datetime"], axis=1)
df = df.dropna()

# Remove invalid fares
df = df[df["fare_amount"] > 0]

# Calculate approximate distance between pickup and drop-off
df["distance"] = np.sqrt(
    (df["dropoff_longitude"] - df["pickup_longitude"]) ** 2 +
    (df["dropoff_latitude"] - df["pickup_latitude"]) ** 2
)

# 2. Identify outliers using boxplot
plt.boxplot(df["fare_amount"])
plt.title("Fare Amount Outliers")
plt.show()

# Identify outliers using IQR
Q1 = df["fare_amount"].quantile(0.25)
Q3 = df["fare_amount"].quantile(0.75)
IQR = Q3 - Q1

outliers = df[
    (df["fare_amount"] < Q1 - 1.5 * IQR) |
    (df["fare_amount"] > Q3 + 1.5 * IQR)
]

print("Number of outliers:", len(outliers))

# 3. Check correlation
print("Correlation Matrix:")
print(df.corr())

# Separate features and target
X = df.drop("fare_amount", axis=1)
y = df["fare_amount"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)

# Random Forest Regression
rf = RandomForestRegressor(
    n_estimators=20, max_depth=10, random_state=42
)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)

# 5. Evaluate and compare models
print("\nLinear Regression:")
print("R2 Score:", r2_score(y_test, lr_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, lr_pred)))

print("\nRandom Forest Regression:")
print("R2 Score:", r2_score(y_test, rf_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, rf_pred)))



# Explanation of the program
# - Preprocessing: Remove unnecessary columns, missing values and invalid fares.
# - Feature engineering: Calculate an approximate distance between pickup and drop-off locations.
# - Outlier detection: Identify unusual fare amounts using the boxplot and Interquartile Range (IQR) method.
# - Correlation: Check the relationship between numerical features using Pearson correlation.
# - Feature selection: Separate input features (X) and target variable (y).
# - Dataset splitting: Divide the dataset into 80% training and 20% testing data.
# - Linear Regression: Predict fare using a linear relationship between features and the target variable.
# - Random Forest Regression: Combine predictions from multiple decision trees.
# - Evaluation: Compare both models using R² and RMSE.
# Evaluation metrics
# Metric	Description	Better value
# R²	Measures how well the model explains the variation in fares.	Higher (closer to 1)
# MSE	Mean Squared Error	Lower
# RMSE	Root Mean Squared Error	Lower (closer to 0)
# Linear Regression vs Random Forest
# Linear Regression	Random Forest
# Linear relationship	Non-linear relationships
# Faster training	Slower training
# Simple model	Ensemble model
# Uses a linear equation	Uses multiple decision trees
# Less flexible	More flexible