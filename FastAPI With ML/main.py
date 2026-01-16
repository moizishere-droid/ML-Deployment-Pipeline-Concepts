from fastapi import FastAPI
from pydantic import BaseModel , Field , computed_field
from typing import Literal ,Annotated,ClassVar
from fastapi.responses import JSONResponse
import pickle
import pandas as pd


# import the ml model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

app = FastAPI()

# pydantic model for input data validation
class UserInput(BaseModel):
    age        : Annotated[int , Field(...,ge=0 , le=120,description="Age of the user in years")]
    weight     : Annotated[float , Field(...,ge=0,description="weight of the user")]
    height     : Annotated[float , Field(...,ge=0 , le=2.5,description="height of the user in meters")]
    income_lpa : Annotated[float , Field(...,ge=0,description="Annual salaray of the user")]
    smoker     : Annotated[bool , Field(...,description="Is user a smoker?")]
    city       : Annotated[str , Field(...,description="The city where the user lives")]
    occupation : Annotated[Literal['retired', 'freelancer', 'student', 'government_job','business_owner', 'unemployed', 'private_job'] , Field(...,description="Occupation of the user")]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        else: 
            return "senior"

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker and self.bmi > 27:
            return "medium"
        else:
            return "low"
        
    tier_1_cities : ClassVar = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
    tier_2_cities : ClassVar = [
        "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
        "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
        "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
        "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
        "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
        "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
    ]

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in self.tier_1_cities:
            return 1
        elif self.city in self.tier_2_cities:
            return 2
        else:
            return 3
        
@app.post('/predict')
def predict_premium(data: UserInput):

    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])

    prediction = model.predict(input_df)[0]

    return JSONResponse(status_code=200, content={'predicted_category': prediction})