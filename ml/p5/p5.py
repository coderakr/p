# Implement K-Nearest Neighbors algorithm on diabetes.csv dataset. Compute confusion
# matrix, accuracy, error rate, precision and recall on the given dataset.
# Dataset link : https://www.kaggle.com/datasets/abdallamahgoub/diabetes

# pip install pandas scikit-learn
# pip3 install pandas scikit-learn -i https://mirrors.aliyun.com/pypi/simple/

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score
)

# Load dataset
df = pd.read_csv("data.csv")

# Separate features and target
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scale the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Create and train KNN model
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

# Predict test data
y_pred = knn.predict(X_test)

# Calculate evaluation metrics
cm = confusion_matrix(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)
error_rate = 1 - accuracy
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)

# Display results
print("Confusion Matrix:")
print(cm)
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Error Rate:", round(error_rate * 100, 2), "%")
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))


# fit()	Calculates the mean and standard deviation of the features.
# transform()	Scales the features using the previously calculated mean and standard deviation.
# fit_transform()	Performs both operations.

# K-Nearest Neighbors (KNN) is a supervised machine learning algorithm used for classification and regression.
# How KNN works
# 1. Choose the value of K (number of neighbors).
# 2. Calculate the distance between the new data point and training data points.
# 3. Select the K nearest neighbors.
# 4. Assign the class based on majority voting (for classification).