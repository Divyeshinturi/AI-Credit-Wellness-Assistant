def calculate_affordability(
    credit_amount,
    duration,
    monthly_income
):

    estimated_emi = (
        credit_amount / duration
    )

    affordability_ratio = (
        estimated_emi /
        monthly_income
    ) * 100

    if affordability_ratio < 20:
        status = "Excellent"

    elif affordability_ratio < 35:
        status = "Good"

    elif affordability_ratio < 50:
        status = "Moderate"

    else:
        status = "High Burden"

    return {

        "estimated_emi":
            round(
                estimated_emi,
                2
            ),

        "affordability_ratio":
            round(
                affordability_ratio,
                2
            ),

        "status":
            status
    }