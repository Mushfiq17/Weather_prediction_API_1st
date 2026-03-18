from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# Load model and scaler
model = joblib.load("weather_model.joblib")
scaler = joblib.load("scaler.joblib")

# Define input structure (20 features)
class WeatherInput(BaseModel):
    features: list

# Home route
@app.get("/")
def home():
    return {"message": "Weather Prediction API is running"}

# Prediction route
@app.post("/predict")
def predict(data: WeatherInput):
    
    # Convert list to numpy array
    input_data = np.array(data.features).reshape(1, -1)

    # Scale input
    scaled_data = scaler.transform(input_data)

    # Predict
    prediction = model.predict(scaled_data)

    return {
        "prediction": int(prediction[0])
    } 