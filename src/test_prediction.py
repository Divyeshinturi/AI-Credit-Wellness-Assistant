from predict import predict_risk

sample_customer = {
    "CheckingAccount": "A11",
    "Duration": 24,
    "CreditHistory": "A34",
    "Purpose": "A43",
    "CreditAmount": 3000,
    "SavingsAccount": "A65",
    "EmploymentSince": "A75",
    "InstallmentRate": 2,
    "PersonalStatusSex": "A93",
    "OtherDebtors": "A101",
    "ResidenceSince": 3,
    "Property": "A121",
    "Age": 35,
    "OtherInstallmentPlans": "A143",
    "Housing": "A152",
    "ExistingCredits": 1,
    "Job": "A173",
    "Dependents": 1,
    "Telephone": "A191",
    "ForeignWorker": "A201"
}

result = predict_risk(
    sample_customer
)

print(result)