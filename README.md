# TB Genomics – Drug Resistance Prediction API

A Machine Learning-based REST API built using **Python, Scikit-learn, and FastAPI** to demonstrate the prediction of Rifampicin resistance in Tuberculosis (TB) using genomic mutation features.

## Project Overview

This project uses a trained Random Forest classification model to predict whether a TB sample is:

- **Resistant (1)**
- **Susceptible (0)**

The model accepts seven binary genomic mutation features and returns a prediction through a REST API.

**Important:** The current model is trained on a synthetic (dummy) dataset for educational and demonstration purposes. It is not clinically validated and must not be used for medical diagnosis or treatment decisions.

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
├── tb_rf_model.pkl
├── features.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Machine Learning Model

Three algorithms were evaluated:

| Algorithm | Accuracy |
|---|---:|
| Decision Tree | 81% |
| Random Forest | 83% |
| SVM | 82% |

**Selected Model:** Random Forest

**Accuracy:** 83%

The Random Forest model was selected because it achieved the highest accuracy among the three tested algorithms.

These results are from a synthetic dataset and do not represent real-world clinical performance.

## API Features

- Accepts genomic mutation data in JSON format.
- Predicts Rifampicin resistance or susceptibility.
- Returns predictions in JSON format.
- Provides interactive API documentation through Swagger UI.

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

Use Python and scikit-learn versions compatible with the saved model. The model was saved using scikit-learn 1.6.1.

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

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks API status |
| POST | `/predict` | Predicts TB drug resistance |

## Prediction API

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
  "prediction": "Resistant",
  "class": 1,
  "note": "Demonstration prediction from a model trained on synthetic data. Not for clinical use."
}
```

The actual prediction depends on the input and trained model.

## Model Input Features

| Feature | Description |
|---|---|
| rpoB_S450L | Simulated rpoB S450L variant indicator |
| rpoB_other_variant | Simulated other rpoB variant indicator |
| katG_S315T | Simulated katG S315T variant indicator |
| inhA_promoter_variant | Simulated inhA promoter variant indicator |
| pncA_variant | Simulated pncA variant indicator |
| embB_variant | Simulated embB variant indicator |
| gyrA_variant | Simulated gyrA variant indicator |

Each feature accepts:

- `1` – Variant present
- `0` – Variant absent

These are illustrative feature names and simulated values, not verified patient genomic measurements.

## Testing

The API was tested using FastAPI Swagger UI.

Tested scenarios include:

- rpoB S450L mutation present.
- No mutations present.
- Multiple mutations present.
- Only other rpoB variant present.
- Other mutations present without rpoB variants.
- Invalid and missing input values.

All five valid test cases returned the expected predictions from the saved model.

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

## Future Improvements

- Integrate real TB genomic mutation datasets.
- Improve model performance using real genomic data.
- Add additional drug resistance prediction models.
- Develop a web-based user interface.
- Implement input validation and API security.
- Generate prediction reports.

## Disclaimer

This project is developed for academic learning, software development, and machine learning demonstration.

The model uses synthetic data and is not intended for clinical use, patient diagnosis, or treatment decisions.

## Author

Developed as an academic Machine Learning and API development project.

**Technologies:** Python | Machine Learning | FastAPI | Scikit-learn
