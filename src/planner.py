def generate_improvement_plan(user_input):

    suggestions = []

    projected_improvement = 0

    # Credit Amount
    if user_input["CreditAmount"] > 2319:

        suggestions.append({
            "suggestion":
                "Reducing the requested loan amount could improve your credit health score and lower overall risk.",
            "impact":
                5
        })

        projected_improvement += 5

    # Duration
    if user_input["Duration"] > 18:

        suggestions.append({
            "suggestion":
                "Selecting a shorter repayment period may strengthen your credit profile and reduce risk.",
            "impact":
                4
        })

        projected_improvement += 4

    # Savings
    if user_input["SavingsAccount"] not in [
        "A64",
        "A65"
    ]:

        suggestions.append({
            "suggestion":
                "Building stronger savings reserves can improve financial stability and creditworthiness.",
            "impact":
                7
        })

        projected_improvement += 7

    # Employment
    if user_input["EmploymentSince"] not in [
        "A74",
        "A75"
    ]:

        suggestions.append({
            "suggestion":
                "Maintaining long-term employment history can positively influence credit risk assessment.",
            "impact":
                5
        })

        projected_improvement += 5

    # No Improvements Needed
    if len(suggestions) == 0:

        suggestions.append({
            "suggestion":
                "Your profile is already strong. Continue maintaining healthy financial habits and timely repayments.",
            "impact":
                0
        })

    return {
        "suggestions":
            suggestions,

        "projected_improvement":
            projected_improvement
    }