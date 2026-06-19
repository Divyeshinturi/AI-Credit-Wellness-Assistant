def generate_explanation(user_input):

    positive_factors = []
    risk_factors = []

    # Credit Amount
    if user_input["CreditAmount"] > 2319:
        risk_factors.append(
            "Your requested loan amount is higher than many applicants in the dataset, which may slightly increase credit risk."
        )
    else:
        positive_factors.append(
            "The requested loan amount is within a range generally associated with lower risk."
        )

    # Loan Duration
    if user_input["Duration"] > 18:
        risk_factors.append(
            "Longer repayment periods are generally associated with higher credit risk."
        )
    else:
        positive_factors.append(
            "The loan duration is manageable and supports a healthier credit profile."
        )

    # Age
    if user_input["Age"] >= 30:
        positive_factors.append(
            "Your age falls within a group that typically demonstrates stronger credit performance."
        )

    # Savings
    if user_input["SavingsAccount"] in [
        "A64",
        "A65"
    ]:
        positive_factors.append(
            "Your savings profile contributes positively to financial stability."
        )

    # Employment
    if user_input["EmploymentSince"] in [
        "A74",
        "A75"
    ]:
        positive_factors.append(
            "Employment history indicates financial consistency and stability."
        )

    # Credit History
    if user_input["CreditHistory"] == "A34":
        positive_factors.append(
            "Credit history reflects responsible borrowing behavior."
        )

    return {
        "positive_factors": positive_factors,
        "risk_factors": risk_factors
    }