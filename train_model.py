from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Train
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("Test accuracy:", model.score(X_test, y_test))

# Save
Path("model").mkdir(exist_ok=True)
joblib.dump(model, "model/iris_model.joblib")

# Reload and confirm it still works
loaded = joblib.load("model/iris_model.joblib")
print("Reloaded accuracy:", loaded.score(X_test, y_test))