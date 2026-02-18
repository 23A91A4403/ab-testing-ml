import os
import pickle
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

# Create models directory if not exists
os.makedirs("api/models", exist_ok=True)

# Load sample dataset
data = load_iris()
X = data.data
y = data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model A: Logistic Regression
model_A = LogisticRegression(max_iter=200)
model_A.fit(X_train, y_train)

# Model B: Decision Tree
model_B = DecisionTreeClassifier()
model_B.fit(X_train, y_train)

# Save models
with open("api/models/model_A.pkl", "wb") as f:
    pickle.dump(model_A, f)

with open("api/models/model_B.pkl", "wb") as f:
    pickle.dump(model_B, f)

print("Models trained and saved successfully.")
