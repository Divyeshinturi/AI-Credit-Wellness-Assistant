import joblib
import pandas as pd

feature_columns = joblib.load(
    "models/feature_columns.pkl"
)


def preprocess_input(user_input):

    # Convert to dataframe
    df = pd.DataFrame([user_input])

    # Apply same encoding used in training
    df = pd.get_dummies(df)

    # Add missing columns
    for col in feature_columns:

        if col not in df.columns:
            df[col] = 0

    # Keep same column order
    df = df[feature_columns]

    return df
