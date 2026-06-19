import streamlit as st
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "src"
        )
    )
)

from predict import predict_risk
from affordability import calculate_affordability

# ==========================
# MAPPINGS
# ==========================

checking_account_options = {
    "< ₹0": "A11",
    "₹0 - ₹20,000": "A12",
    "> ₹20,000": "A13",
    "No Checking Account": "A14"
}

credit_history_options = {
    "No Credits Taken": "A30",
    "All Credits Paid Back": "A31",
    "Existing Credits Paid Back": "A32",
    "Delay in Paying Credits": "A33",
    "Critical Credit History": "A34"
}

savings_options = {
    "< ₹10,000": "A61",
    "₹10,000 - ₹50,000": "A62",
    "₹50,000 - ₹1,00,000": "A63",
    "> ₹1,00,000": "A64",
    "Unknown / No Savings": "A65"
}

employment_options = {
    "Unemployed": "A71",
    "< 1 Year": "A72",
    "1 - 4 Years": "A73",
    "4 - 7 Years": "A74",
    "> 7 Years": "A75"
}

housing_options = {
    "Rent": "A151",
    "Own House": "A152",
    "Free Housing": "A153"
}

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="AI Credit Wellness Assistant",
    page_icon="💳",
    layout="wide"
)

# ==========================
# SIDEBAR
# ==========================

st.sidebar.title("💳 AI Credit Wellness Assistant")

st.sidebar.markdown("""
### Features

✅ Credit Risk Prediction

✅ Credit Health Score

✅ Risk Explanation

✅ Improvement Planner

✅ Future Score Simulator
""")

# ==========================
# HEADER
# ==========================

st.title("💳 AI Credit Wellness Assistant")

st.caption(
    "AI-powered credit scoring, explanation and improvement planning system"
)

st.info(
    """
    This application predicts credit risk using machine learning,
    explains the factors influencing the prediction,
    and provides actionable recommendations to improve credit health.
    """
)

st.markdown("### Customer Information")

# ==========================
# MAIN INPUTS
# ==========================

col1, col2 = st.columns(2)

with col1:

    duration = st.number_input(
        "Loan Duration (Months)",
        min_value=4,
        max_value=72,
        value=24
    )

    credit_amount = st.number_input(
        "Credit Amount",
        min_value=250,
        max_value=20000,
        value=3000
    )

with col2:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=35
    )

    monthly_income = st.number_input(
        "Monthly Income (₹)",
        min_value=1000,
        max_value=1000000,
        value=50000
    )

    installment_rate = st.selectbox(
        "Installment Rate",
        [1, 2, 3, 4]
    )

# ==========================
# ADVANCED INPUTS
# ==========================

with st.expander("⚙ Advanced Financial Details"):

    checking_account = st.selectbox(
        "Checking Account Status",
        list(checking_account_options.keys())
    )

    credit_history = st.selectbox(
        "Credit History",
        list(credit_history_options.keys())
    )

    savings_account = st.selectbox(
        "Savings Account",
        list(savings_options.keys())
    )

    employment_since = st.selectbox(
        "Employment Duration",
        list(employment_options.keys())
    )

    housing = st.selectbox(
        "Housing Type",
        list(housing_options.keys())
    )

    existing_credits = st.selectbox(
        "Existing Credits",
        [1, 2, 3, 4]
    )

    dependents = st.selectbox(
        "Dependents",
        [1, 2]
    )

# ==========================
# PREDICT BUTTON
# ==========================

if st.button("🔍 Predict Credit Risk"):

    sample_customer = {

        "CheckingAccount":
            checking_account_options[checking_account],

        "Duration":
            duration,

        "CreditHistory":
            credit_history_options[credit_history],

        "Purpose":
            "A43",

        "CreditAmount":
            credit_amount,

        "SavingsAccount":
            savings_options[savings_account],

        "EmploymentSince":
            employment_options[employment_since],

        "InstallmentRate":
            installment_rate,

        "PersonalStatusSex":
            "A93",

        "OtherDebtors":
            "A101",

        "ResidenceSince":
            3,

        "Property":
            "A121",

        "Age":
            age,

        "OtherInstallmentPlans":
            "A143",

        "Housing":
            housing_options[housing],

        "ExistingCredits":
            existing_credits,

        "Job":
            "A173",

        "Dependents":
            dependents,

        "Telephone":
            "A191",

        "ForeignWorker":
            "A201"
    }

    result = predict_risk(sample_customer)

    affordability = calculate_affordability(
        credit_amount,
        duration,
        monthly_income
    )

    st.success("Prediction Completed Successfully")

    # ==========================
    # METRICS
    # ==========================

    st.subheader("📊 Credit Analysis")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "Credit Health Score",
            result["credit_health_score"]
        )

    with m2:
        st.metric(
            "Risk Probability",
            f"{result['risk_probability']}%"
        )

    with m3:

        category = result["category"]

        if category == "Excellent":
            st.success(category)

        elif category == "Good":
            st.info(category)

        elif category == "Fair":
            st.warning(category)

        else:
            st.error(category)

    # ==========================
    # SCORE BAR
    # ==========================

    st.subheader("💳 Credit Health Score")

    st.progress(
        result["credit_health_score"] / 100
    )

    score = result["credit_health_score"]

    if score >= 90:
        st.success(f"Excellent Score: {score}/100")

    elif score >= 75:
        st.info(f"Good Score: {score}/100")

    elif score >= 60:
        st.warning(f"Fair Score: {score}/100")

    else:
        st.error(f"High Risk Score: {score}/100")

    # ==========================
    # POSITIVE FACTORS
    # ==========================

    st.subheader("✅ Positive Factors")

    for factor in result["positive_factors"]:
        st.success(factor)

    # ==========================
    # RISK FACTORS
    # ==========================

    st.subheader("⚠ Risk Factors")

    if len(result["risk_factors"]) == 0:
        st.info("No major risk factors detected.")
    else:
        for factor in result["risk_factors"]:
            st.warning(factor)

    # ==========================
    # IMPROVEMENT PLAN
    # ==========================

    st.subheader("📈 Improvement Planner")

    for item in result["improvement_plan"]:

        st.info(
            f"{item['suggestion']} "
            f"(Potential Impact: +{item['impact']})"
        )

    # ==========================
    # FUTURE SCORE
    # ==========================

    st.subheader("🚀 Future Score Simulator")

    st.metric(
        "Projected Score",
        result["projected_score"]
    )

    # ==========================
    # AFFORDABILITY ANALYSIS
    # ==========================

    st.subheader("💰 Affordability Analysis")

    a1, a2, a3 = st.columns(3)

    with a1:
        st.metric(
            "Monthly Income",
            f"₹{monthly_income:,.0f}"
        )

    with a2:
        st.metric(
            "Estimated EMI",
            f"₹{affordability['estimated_emi']:,.0f}"
        )

    with a3:
        st.metric(
            "Affordability Ratio",
            f"{affordability['affordability_ratio']}%"
        )

    status = affordability["status"]

    if status == "Excellent":
        st.success(
            f"Affordability Status: {status}"
        )

    elif status == "Good":
        st.info(
            f"Affordability Status: {status}"
        )

    elif status == "Moderate":
        st.warning(
            f"Affordability Status: {status}"
        )

    else:
        st.error(
            f"Affordability Status: {status}"
        )