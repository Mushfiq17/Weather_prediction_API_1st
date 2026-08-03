# Weather Prediction API (FastAPI + Machine Learning)

A high-performance RESTful API built with **FastAPI** that serves real-time weather predictions using a pre-trained Scikit-learn machine learning model.

## 🚀 Features
- Exposes a `/predict` endpoint that accepts 20 input weather features via JSON
- Automatically scales input data using a pre-fitted `scaler.joblib` pipeline
- Returns instant weather predictions (e.g., temperature) as JSON responses
- Built with FastAPI for automatic interactive API documentation (`/docs`)
- Input validation using Pydantic models

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Framework:** FastAPI
- **ML Library:** Scikit-learn
- **Serialization:** Joblib
- **Data Validation:** Pydantic
- **Server:** Uvicorn

## Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Mushfiq17/Weather_prediction_API_1st.git
