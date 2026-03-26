import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib


data = pd.read_csv("fault_dataset.csv", header=None)

X = data.iloc[:, :-1].values   # first 64 columns
y = data.iloc[:, -1].values    # last column

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("Accuracy:", acc)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

joblib.dump(model, "fault_model.pkl")

print("\nModel saved as fault_model.pkl")