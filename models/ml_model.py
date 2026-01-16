import pandas as pd
import joblib
import tensorflow as tf

MODEL_PATH = "student_score_model.keras"
SCALER_PATH = "scaler.pkl"

# Load model and scaler once
model = tf.keras.models.load_model(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict_score(input_dict):
    """
    input_dict: dictionary of input features
    returns: predicted exam score (float)
    """

    df = pd.DataFrame([input_dict])

    # One-hot encode
    df_encoded = pd.get_dummies(df)

    # Align columns with training data
    df_encoded = df_encoded.reindex(
        columns=scaler.feature_names_in_,
        fill_value=0
    )

    # Scale input
    df_scaled = scaler.transform(df_encoded)

    # Predict
    prediction = model.predict(df_scaled)

    return float(prediction[0][0])
