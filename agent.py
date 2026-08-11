import joblib
import pandas as pd

# Load trained ML model
model = joblib.load("inventory_reorder_model.pkl")

# Load feature list
features = joblib.load("inventory_features.pkl")


def predict_inventory(data):
    """
    Predict whether a product needs reordering.
    """

    # Convert input data into DataFrame
    input_data = pd.DataFrame([data])

    # Make sure features are in the same order
    input_data = input_data[features]

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Generate result
    if prediction == 1:
        result = "REORDER REQUIRED"
        recommendation = (
            "Stock level is low. This product should be restocked soon."
        )
    else:
        result = "NO REORDER REQUIRED"
        recommendation = (
            "Current stock level is sufficient. No immediate reorder is required."
        )

    return {
        "prediction": int(prediction),
        "result": result,
        "recommendation": recommendation
    }