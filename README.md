# TB Genomics – Drug Resistance Prediction API

A Machine Learning-based REST API built using **Python, Scikit-learn, and FastAPI** to demonstrate the prediction of Tuberculosis (TB) drug resistance using genomic mutation features.

The application currently supports two drug resistance prediction models:

- Rifampicin (RIF) resistance prediction
- Isoniazid (INH) resistance prediction

## Project Overview

This project uses two separately trained Random Forest classification models to predict whether a TB sample is:

- **Resistant (1)**
- **Susceptible (0)**

The API accepts genomic mutation features in JSON format and returns predictions through REST endpoints.

**Important:** Both models are trained using synthetic (dummy) datasets for educational and demonstration purposes. They are not clinically validated and must not be used for medical diagnosis or treatment decisions.

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- Joblib
- Uvicorn
- Git and GitHub

## Project Structure

```text
TB-Genomics-API/
│
├── main.py
│
├── tb_rf_model.pkl
├── features.json
│
├── inh_rf_model.pkl
├── inh_features.json
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Machine Learning Models

The project uses two independent Random Forest classification models.

### 1. Rifampicin Resistance Prediction

Three algorithms were evaluated:

| Algorithm     | Accuracy |
| ------------- | -------: |
| Decision Tree |      81% |
| Random Forest |      83% |
| SVM           |      82% |

**Selected Model:** Random Forest

**Accuracy:** 83%

The Random Forest model was selected because it achieved the highest accuracy among the three evaluated algorithms.

**Target variable:** `RIF_BINARY_PHENOTYPE`

**Model file:** `tb_rf_model.pkl`

**Feature file:** `features.json`

### 2. Isoniazid Resistance Prediction

A separate Random Forest model was developed for Isoniazid resistance prediction.

The model was evaluated using six mutation features. Feature selection experiments compared all six features against the two strongest features.

| Feature configuration | 5-fold CV accuracy |
| --------------------- | -----------------: |
| All six features      |              68.8% |
| Selected two features |              74.6% |

**Selected Model:** Random Forest using two selected features.

**Selected features:**

- `katG_S315T`
- `inhA_promoter_variant`

**Target variable:** `INH_BINARY_PHENOTYPE`

**Model file:** `inh_rf_model.pkl`

**Feature file:** `inh_features.json`

The API accepts all six Isoniazid mutation inputs, but the current trained model uses only the two selected features for prediction.

The 74.6% result is cross-validation accuracy, not the final model's held-out test accuracy.

**Note:** All reported performance results are based on synthetic data and do not represent real-world clinical performance.

## API Features

- Predicts Rifampicin resistance or susceptibility.
- Predicts Isoniazid resistance or susceptibility.
- Uses separate Random Forest models for each drug.
- Accepts genomic mutation data in JSON format.
- Returns predictions in JSON format.
- Provides interactive API documentation through Swagger UI.
- Supports integration with a web-based frontend.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/TB-Genomics-API.git
```

### 2. Navigate to the project folder

```bash
cd TB-Genomics-API
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

Use Python and scikit-learn versions compatible with the saved models. The models were saved using scikit-learn 1.6.1.

### 6. Run the FastAPI server

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

### Available Endpoints

| Method | Endpoint             | Description                    |
| ------ | -------------------- | ------------------------------ |
| GET    | `/`                  | Checks API status              |
| POST   | `/predict`           | Predicts Rifampicin resistance |
| POST   | `/predict/isoniazid` | Predicts Isoniazid resistance  |

## 1. Rifampicin Prediction API

**Endpoint:**

```text
POST /predict
```

### Sample Request

```json
{
  "rpoB_S450L": 1,
  "rpoB_other_variant": 0,
  "katG_S315T": 1,
  "inhA_promoter_variant": 0,
  "pncA_variant": 0,
  "embB_variant": 0,
  "gyrA_variant": 0
}
```

### Sample Response

```json
{
  "drug": "Rifampicin",
  "prediction": "Resistant",
  "class": 1,
  "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
}
```

The actual prediction depends on the input and trained model.

## 2. Isoniazid Prediction API

**Endpoint:**

```text
POST /predict/isoniazid
```

### Sample Request

```json
{
  "katG_S315T": 1,
  "katG_other_variant": 0,
  "inhA_promoter_variant": 1,
  "fabG1_inhA_variant": 0,
  "ahpC_promoter_variant": 0,
  "katG_deletion": 0
}
```

### Sample Response

```json
{
  "drug": "Isoniazid",
  "prediction": "Resistant",
  "class": 1,
  "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
}
```

The API accepts six mutation inputs, but the current Isoniazid model uses only `katG_S315T` and `inhA_promoter_variant` to generate predictions.

The actual prediction depends on the input and trained model.

## Model Input Features

### Rifampicin Features

| Feature                 | Description                               |
| ----------------------- | ----------------------------------------- |
| `rpoB_S450L`            | Simulated rpoB S450L variant indicator    |
| `rpoB_other_variant`    | Simulated other rpoB variant indicator    |
| `katG_S315T`            | Simulated katG S315T variant indicator    |
| `inhA_promoter_variant` | Simulated inhA promoter variant indicator |
| `pncA_variant`          | Simulated pncA variant indicator          |
| `embB_variant`          | Simulated embB variant indicator          |
| `gyrA_variant`          | Simulated gyrA variant indicator          |

### Isoniazid Features

| Feature                 | Description                               |
| ----------------------- | ----------------------------------------- |
| `katG_S315T`            | Simulated katG S315T variant indicator    |
| `katG_other_variant`    | Simulated other katG variant indicator    |
| `inhA_promoter_variant` | Simulated inhA promoter variant indicator |
| `fabG1_inhA_variant`    | Simulated fabG1-inhA variant indicator    |
| `ahpC_promoter_variant` | Simulated ahpC promoter variant indicator |
| `katG_deletion`         | Simulated katG deletion indicator         |

Each feature accepts:

- `1` – Variant present
- `0` – Variant absent

These are illustrative feature names and simulated values, not verified patient genomic measurements.

## Testing

The APIs were tested using FastAPI Swagger UI.

### Rifampicin Testing

Test scenarios include:

- rpoB S450L mutation present.
- No mutations present.
- Multiple mutations present.
- Only other rpoB variant present.
- Other mutations present without rpoB variants.
- Invalid and missing input values.

Five valid test cases were checked against the saved Rifampicin model.

### Isoniazid Testing

Four combinations of the two selected model features were tested:

- Neither selected mutation present.
- Only katG S315T present.
- Only inhA promoter variant present.
- Both selected mutations present.

All four combinations were checked against the saved Isoniazid model.

## Deployment

The API can be deployed using cloud hosting platforms such as Render.

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

After deployment, the API can be accessed through its public URL.

Ensure that all four model and feature files are included in the deployment repository.

## Future Improvements

- Integrate real TB genomic mutation datasets.
- Improve model performance using real genomic data.
- Add additional drug resistance prediction models.
- Develop a web-based user interface.
- Implement input validation and API security.
- Generate prediction reports.
- Evaluate models using independent real-world datasets.

## Disclaimer

This project is developed for academic learning, software development, and machine learning demonstration.

Both prediction models use synthetic data. Their outputs are not clinically validated and are not intended for patient diagnosis, treatment decisions, or medical use.

## Author

Developed as an academic Machine Learning and API development project.

**Technologies:** Python | Machine Learning | Random Forest | FastAPI | Scikit-learn
