from pathlib import Path 

import joblib
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Iris Model API")

model = joblib.load(Path("model") / "iris_model.joblib")

CLASS_NAMES = ["setosa" , "versicolor" , "virginica"]

class IrisInput(BaseModel):
    sepal_length : float 
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/health")
def health():
    return {"status" : "ok"}

@app.post("/predict")
def predict(data:IrisInput):
    
    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width,
    ]]
    
    class_id = int(model.predict(features)[0])
    
    return {
        "class_id" : class_id ,
        "class_name" : CLASS_NAMES[class_id]
    }