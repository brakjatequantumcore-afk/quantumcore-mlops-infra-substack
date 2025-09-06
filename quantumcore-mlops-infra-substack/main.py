from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class InputData(BaseModel):
    user_behavior: float
    activity_time: float

@app.post("/predict")
def predict(data: InputData):
    score = 0.6 * data.user_behavior + 0.4 * data.activity_time + random.random() * 0.1
    return {"prediction_score": round(score, 3)}
