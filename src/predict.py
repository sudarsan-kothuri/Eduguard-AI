import os
import pickle

def load_model():
    # Get project root folder
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Correct path to model
    model_path = os.path.join(base_dir, "models", "dropout_model.pkl")

    print("Loading model from:", model_path)  # Debug line

    with open(model_path, "rb") as f:
        return pickle.load(f)

def predict_student(data):
    model = load_model()
    import numpy as np

    data = np.array(data).reshape(1, -1)

    prediction = model.predict(data)[0]
    proba = model.predict_proba(data)

    if proba.shape[1] > 1:
        probability = proba[0][1]
    else:
        probability = 0.0

    return prediction, probability