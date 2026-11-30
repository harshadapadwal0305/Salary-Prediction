
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from pathlib import Path
import pickle

app = FastAPI(title="Salary Prediction API")

# Project paths
BASE_DIR = Path(__file__).resolve().parent
FRONTEND_FILE = BASE_DIR / "frontend" / "index.html"

# Load trained model and scaler
with open(BASE_DIR / "final_model.pkl", "rb") as file:
    final_model = pickle.load(file)

with open(BASE_DIR / "scaler.pkl", "rb") as file:
    scaler = pickle.load(file)


# Input schema
class Employee(BaseModel):
    age: int = Field(ge=18, le=60)
    exp: float = Field(ge=0, le=42)


# Homepage
@app.get("/")
def home():
    return FileResponse(FRONTEND_FILE)


# Salary prediction
@app.post("/predict")
def predict(data: Employee):

    # Maximum possible experience based on age
    max_experience = data.age - 18

    # Validate experience
    if data.exp > max_experience:
        raise HTTPException(
            status_code=400,
            detail=f"Experience cannot be more than {max_experience} years for your age."
        )

    # Keep the same feature order used during model training
    input_data = [[data.exp, data.age]]

    # Scale input
    scaled_data = scaler.transform(input_data)

    # Predict salary
    prediction = final_model.predict(scaled_data)[0]

    # Prevent negative salary predictions
    if prediction < 0:
        raise HTTPException(
            status_code=400,
            detail="Unable to predict a valid salary for these details. Please check your inputs."
        )

    return {
        "Predicted Salary": round(float(prediction), 2)
    }
