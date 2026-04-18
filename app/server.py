from fastapi import FastAPI
import numpy as np
import os

app = FastAPI(title="Secure AI Inference Service")

@app.get("/")
def read_root():
    """
    A simple endpoint to demonstrate the AI service is running.
    """
    # Simulate a small AI-related task (generating a random tensor shape)
    random_data = np.random.rand(3, 3)
    
    return {
        "status": "Healthy",
        "security": "Hardened",
        "user_id": os.getuid(),
        "random_tensor_shape": random_data.shape
    }

@app.get("/predict")
def predict():
    """
    Mock prediction endpoint.
    """
    return {"prediction": "Success", "model": "Mock-LLM-v1"}