# AI Credit Wellness Assistant

## Overview

AI Credit Wellness Assistant is a machine learning-powered web application that predicts customer credit risk and provides actionable recommendations to improve credit health.

The system analyzes customer financial information, estimates credit risk, explains key risk factors, suggests improvement strategies, simulates future credit scores, and evaluates loan affordability.

---

## Features

- Credit Risk Prediction
- Credit Health Score (0–100)
- Risk Explanation Engine
- Improvement Planner
- Future Score Simulator
- Affordability Analysis
- Interactive Streamlit Dashboard

---

## Dataset

**German Credit Dataset**

The dataset contains customer financial information such as:

- Credit Amount
- Loan Duration
- Credit History
- Savings Account Status
- Employment Duration
- Housing Type
- Existing Credits
- Age
- Dependents

---

## Machine Learning Models

- Logistic Regression (Selected Model)
- Random Forest (Comparison Model)

---

## Evaluation Metrics

| Metric | Score |
|----------|----------|
| Accuracy | 78.5% |
| Precision | 66.0% |
| Recall | 58.3% |
| F1 Score | 61.9% |
| ROC-AUC | 0.80 |

---

## Affordability Analysis

A financial affordability module was added to help users understand whether a loan is realistically affordable based on their income.

### Inputs

- Credit Amount
- Loan Duration
- Monthly Income

### Calculations

- Estimated EMI
- Affordability Ratio

### Outputs

- Estimated EMI
- Affordability Ratio (%)
- Affordability Status

### Affordability Categories

| Affordability Ratio | Status |
|--------------------|---------|
| Below 20% | Excellent |
| 20% - 35% | Good |
| 35% - 50% | Moderate |
| Above 50% | High Burden |

---

## Project Workflow

```text
Customer Information
        ↓
Data Preprocessing
        ↓
Machine Learning Model
        ↓
Credit Risk Prediction
        ↓
Credit Health Score
        ↓
Risk Explanation
        ↓
Improvement Planner
        ↓
Future Score Simulator
        ↓
Affordability Analysis
```

---

## Project Structure

```text
Task_1/
├── app/
│   └── app.py
│
├── data/
│
├── models/
│   ├── credit_risk_model.pkl
│   ├── scaler.pkl
│   ├── feature_columns.pkl
│   └── random_forest.pkl
│
├── notebooks/
│
├── reports/
│
├── src/
│   ├── predict.py
│   ├── preprocessor.py
│   ├── explanation.py
│   ├── planner.py
│   └── affordability.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
streamlit run app/app.py
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Streamlit
- Git
- GitHub

---

## Future Improvements

- Early Warning Credit Alerts
- Real-Time Credit Monitoring
- Enhanced Score Simulation

---

## Author

**Divyesh**

B.E. Computer Science Engineering  
Sathyabama Institute of Science and Technology