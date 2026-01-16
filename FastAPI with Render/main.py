from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.schema.user_input import UserInput
from app.schema.prediction_reponses import PredictionResponse
from app.model.predict import predict_output, MODEL_NAME, MODEL_VERSION, model

app = FastAPI()

# Human readable API root endpoint --> human can know api is good to use
@app.get('/home')
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API"}

# Machine health check endpoint --> machine can know api is good to use
@app.get('/health')
def health_check():
    return {
        "status": "OK",
        "model_name": MODEL_NAME,
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }

# Prediction endpoint
@app.post('/predict' , response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={'response': prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})