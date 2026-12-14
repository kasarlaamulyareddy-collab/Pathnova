import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("dataset.csv")

# Separate features and target
X = df.drop("career", axis=1)
y = df["career"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

print("ML model trained successfully!")

# Test a new student profile
student = [[1, 1, 0, 1, 1]]

prediction = model.predict(student)

print("Recommended Career:", prediction[0])