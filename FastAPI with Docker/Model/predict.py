import pickle
import pandas as pd

# import the ml model
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


# MLFlow --> its get from here after model deployment
MODEL_NAME = "Insurance_Premium_Prediction_Model"
MODEL_VERSION = "1.0.0"

# get class labels from model
class_label = model.classes_.tolist()


def predict_output(user_data : dict):

    df = pd.DataFrame([user_data])
    
    # predict the class label
    predicted_class  = model.predict(df)[0] # low, medium, high
    
    # get probabilities for each class
    probabilities = model.predict_proba(df)[0] # [0.1, 0.3, 0.6] for 3 classes
    confidence_score = max(probabilities) # get the highest probability score

    # create mapping: {class_name:probability}
    class_prob = dict(zip(class_label, map(lambda x: round(x, 4), probabilities)))

    return {
        'predicted_class': predicted_class,
        'confidence_score': round(confidence_score, 4),
        'class_probabilities': class_prob
    }