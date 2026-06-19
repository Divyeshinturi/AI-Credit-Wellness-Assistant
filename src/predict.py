import joblib

from preprocessor import preprocess_input
from explanation import generate_explanation
from planner import generate_improvement_plan


# Load model and scaler
model = joblib.load("models/credit_risk_model.pkl")
scaler = joblib.load("models/scaler.pkl")


def get_score_category(score):

    if score >= 90:
        return "Excellent"

    elif score >= 75:
        return "Good"

    elif score >= 60:
        return "Fair"

    elif score >= 40:
        return "Poor"

    else:
        return "High Risk"


def calculate_credit_health_score(risk_probability):

    score = round((1 - risk_probability) * 100)

    return score


def predict_risk(user_input):

    # Preprocess input
    processed_data = preprocess_input(user_input)

    # Scale input
    scaled_data = scaler.transform(processed_data)

    # Prediction
    prediction = model.predict(scaled_data)[0]

    # Risk probability
    risk_probability = model.predict_proba(
        scaled_data
    )[0][1]

    # Credit Health Score
    credit_health_score = calculate_credit_health_score(
        risk_probability
    )

    # Category
    category = get_score_category(
        credit_health_score
    )

    # Explanation
    explanation = generate_explanation(
        user_input
    )

    # Improvement Plan
    plan = generate_improvement_plan(
        user_input
    )

    # Future Projected Score
    projected_score = min(
        100,
        credit_health_score +
        plan["projected_improvement"]
    )

    return {
        "prediction": int(prediction),

        "risk_probability": float(
            round(risk_probability * 100, 2)
        ),

        "credit_health_score":
            credit_health_score,

        "category":
            category,

        "positive_factors":
            explanation["positive_factors"],

        "risk_factors":
            explanation["risk_factors"],

        "improvement_plan":
            plan["suggestions"],

        "projected_score":
            projected_score
    }