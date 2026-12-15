
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# 1. Load dataset
df = pd.read_csv("uber.csv")

# 2. Pre-process dataset
df = df.drop(columns=["key", "Unnamed: 0"], errors="ignore")
df["pickup_datetime"] = pd.to_datetime(
    df["pickup_datetime"], errors="coerce", utc=True
)

df = df.dropna()

df = df[
    (df["fare_amount"] > 0) &
    (df["pickup_longitude"].between(-180, 180)) &
    (df["pickup_latitude"].between(-90, 90)) &
    (df["dropoff_longitude"].between(-180, 180)) &
    (df["dropoff_latitude"].between(-90, 90)) &
    (df["passenger_count"].between(1, 6))
].copy()

# Extract time features
df["hour"] = df["pickup_datetime"].dt.hour
df["day"] = df["pickup_datetime"].dt.day
df["month"] = df["pickup_datetime"].dt.month

# Calculate distance using Haversine formula
lat1 = np.radians(df["pickup_latitude"])
lat2 = np.radians(df["dropoff_latitude"])
lon1 = np.radians(df["pickup_longitude"])
lon2 = np.radians(df["dropoff_longitude"])

a = (np.sin((lat2 - lat1) / 2) ** 2 +
     np.cos(lat1) * np.cos(lat2) *
     np.sin((lon2 - lon1) / 2) ** 2)

df["distance"] = 6371 * 2 * np.arcsin(np.sqrt(a))

df = df[df["distance"] > 0]

# 3. Identify outliers using IQR
Q1 = df["fare_amount"].quantile(0.25)
Q3 = df["fare_amount"].quantile(0.75)
IQR = Q3 - Q1

df = df[
    df["fare_amount"].between(
        max(0, Q1 - 1.5 * IQR),
        Q3 + 1.5 * IQR
    )
].copy()

print("Cleaned dataset shape:", df.shape)

# 4. Check correlation
features = [
    "pickup_longitude", "pickup_latitude",
    "dropoff_longitude", "dropoff_latitude",
    "passenger_count", "hour", "day", "month", "distance"
]

plt.figure(figsize=(10, 7))
sns.heatmap(
    df[features + ["fare_amount"]].corr(),
    annot=True, cmap="coolwarm", fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# 5. Split data
X = df[features]
y = df["fare_amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)
pred_lr = lr.predict(X_test)

# 7. Random Forest Regression
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
pred_rf = rf.predict(X_test)

# 8. Evaluate models
for name, pred in [
    ("Linear Regression", pred_lr),
    ("Random Forest", pred_rf)
]:
    print("\n", name)
    print("R2 Score:", round(r2_score(y_test, pred), 4))
    print("RMSE:", round(np.sqrt(mean_squared_error(y_test, pred)), 4))
    print("MAE:", round(mean_absolute_error(y_test, pred), 4))
