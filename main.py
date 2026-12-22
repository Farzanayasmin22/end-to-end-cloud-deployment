import os
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Iris Model API (SageMaker)")

# SageMaker extracts model.tar.gz into /opt/ml/model.
# Locally we can override this with the MODEL_DIR environment variable.
MODEL_DIR = os.environ.get("MODEL_DIR", "/opt/ml/model")
model = joblib.load(Path(MODEL_DIR) / "iris_model.joblib")

CLASS_NAMES = ["setosa", "versicolor", "virginica"]


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


@app.get("/ping")
def ping():
    return {"status": "ok"}


@app.post("/invocations")
def invocations(data: IrisInput):
    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width,
    ]]
    
    class_id = int(model.predict(features)[0])
    return {"class_id": class_id, "class_name": CLASS_NAMES[class_id]}