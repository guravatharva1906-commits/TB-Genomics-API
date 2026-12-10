
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import json
import pandas as pd

# Create FastAPI application
app = FastAPI(
    title="TB Genomics Prediction API",
    description="Demonstration API for rifampicin resistance prediction"
)

# Load saved model
model = joblib.load("tb_rf_model.pkl")

# Load feature names
with open("features.json", "r") as f:
    features = json.load(f)


# Define input format
class MutationData(BaseModel):
    rpoB_S450L: int
    rpoB_other_variant: int
    katG_S315T: int
    inhA_promoter_variant: int
    pncA_variant: int
    embB_variant: int
    gyrA_variant: int


@app.get("/")
def home():
    return {
        "message": "TB Genomics API is running!"
    }


@app.post("/predict")
def predict(data: MutationData):

    # Convert input into DataFrame
    input_data = pd.DataFrame(
        [[getattr(data, feature) for feature in features]],
        columns=features
    )

    # Predict
    prediction = int(model.predict(input_data)[0])

    result = "Resistant" if prediction == 1 else "Susceptible"

    return {
        "prediction": result,
        "class": prediction,
        "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
    }
