

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal
import joblib
import json
import pandas as pd

# Create FastAPI application
app = FastAPI(
    title="TB Genomics Prediction API",
    description="Demonstration API for Rifampicin and Isoniazid resistance prediction"
)

# =====================================
# 1. LOAD RIFAMPICIN MODEL
# =====================================

model = joblib.load("tb_rf_model.pkl")

with open("features.json", "r") as f:
    features = json.load(f)


# =====================================
# 2. LOAD ISONIAZID MODEL
# =====================================

inh_model = joblib.load("inh_rf_model.pkl")

with open("inh_features.json", "r") as f:
    inh_features = json.load(f)


# =====================================
# 3. RIFAMPICIN INPUT FORMAT
# =====================================

class MutationData(BaseModel):
    rpoB_S450L: Literal[0, 1]
    rpoB_other_variant: Literal[0, 1]
    katG_S315T: Literal[0, 1]
    inhA_promoter_variant: Literal[0, 1]
    pncA_variant: Literal[0, 1]
    embB_variant: Literal[0, 1]
    gyrA_variant: Literal[0, 1]


# =====================================
# 4. ISONIAZID INPUT FORMAT
# =====================================

class INHMutationData(BaseModel):
    katG_S315T: Literal[0, 1]
    katG_other_variant: Literal[0, 1]
    inhA_promoter_variant: Literal[0, 1]
    fabG1_inhA_variant: Literal[0, 1]
    ahpC_promoter_variant: Literal[0, 1]
    katG_deletion: Literal[0, 1]


# =====================================
# 5. HOME ROUTE
# =====================================

@app.get("/")
def home():
    return {
        "message": "TB Genomics API is running!",
        "available_drugs": [
            "Rifampicin",
            "Isoniazid"
        ]
    }


# =====================================
# 6. RIFAMPICIN PREDICTION
# =====================================

@app.post("/predict")
def predict(data: MutationData):

    input_data = pd.DataFrame(
        [[getattr(data, feature) for feature in features]],
        columns=features
    )

    prediction = int(model.predict(input_data)[0])

    result = "Resistant" if prediction == 1 else "Susceptible"

    return {
        "drug": "Rifampicin",
        "prediction": result,
        "class": prediction,
        "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
    }


# =====================================
# 7. ISONIAZID PREDICTION
# =====================================

@app.post("/predict/isoniazid")
def predict_isoniazid(data: INHMutationData):

    # Select features used during INH model training
    input_data = pd.DataFrame(
        [[getattr(data, feature) for feature in inh_features]],
        columns=inh_features
    )

    prediction = int(inh_model.predict(input_data)[0])

    result = "Resistant" if prediction == 1 else "Susceptible"

    return {
        "drug": "Isoniazid",
        "prediction": result,
        "class": prediction,
        "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
    }
