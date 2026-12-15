import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Read the dataset
df = pd.read_csv("data.csv")

# 2. Separate features and target
X = df.drop(["RowNumber", "CustomerId", "Surname", "Exited"], axis=1)
y = df["Exited"]

# Convert categorical data into numerical data
X = pd.get_dummies(X, columns=["Geography", "Gender"], dtype=int)

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Normalize the data
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 4. Initialize and build the neural network
model = MLPClassifier(
    hidden_layer_sizes=(16, 8),
    activation="relu",
    solver="adam",
    max_iter=500,
    early_stopping=True,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Predict the results
y_pred = model.predict(X_test)

# 5. Print accuracy and confusion matrix
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))





# - **Load dataset:** Read the bank customer churn dataset using Pandas.
# - **Feature selection:** Remove unnecessary columns and separate input features and target variable (`Exited`).
# - **One-hot encoding:** Convert categorical features such as Geography and Gender into numerical values.
# - **Split dataset:** Divide the dataset into 80% training and 20% testing data.
# - **Standardization:** Scale the features using StandardScaler for efficient learning.
# - **Build neural network:** Initialize MLPClassifier with two hidden layers containing 16 and 8 neurons.
# - **Activation function:** Use ReLU to introduce non-linearity.
# - **Optimization:** Use Adam optimizer to update weights and minimize loss.
# - **Early stopping:** Stop training when validation performance stops improving to reduce overfitting.
# - **Train model:** Train the neural network using the training dataset.
# - **Prediction:** Predict whether a customer will stay or leave the bank.
# - **Evaluation:** Calculate the accuracy score and confusion matrix to measure model performance.