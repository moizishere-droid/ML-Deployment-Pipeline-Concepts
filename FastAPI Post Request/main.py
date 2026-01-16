from fastapi import FastAPI , Path , HTTPException , Query
import json
from pydantic import BaseModel , Field , computed_field
from typing import Annotated , Literal
from fastapi.responses import JSONResponse

app = FastAPI()

class Patient(BaseModel):
    id : Annotated[str,Field(...,description="ID of the Patient",example="P001")]
    name : Annotated[str,Field(...,description="Name of the Patient",example="Abdul Moiz")] 
    city : Annotated[str,Field(...,description="City of the Patient",example="Karachi")]
    age : Annotated[int,Field(...,gt=0,lt=100,description="Age of the Patient",example="23")]
    gender : Annotated[Literal["Male","Female"],Field(...,description="Gender of the Patient",example="Male/Female")]
    height : Annotated[float,Field(...,gt=0,description="Height of the Patient",example="1.72")]
    weight : Annotated[float,Field(...,gt=0,description="Weight of the Patient",example="65.3")]
    
    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/(self.height**2),2)
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi <18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Normal"
        else:
            return "Obese"
        

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data

def save_data(data):
    with open("patients.json","w") as f:
        json.dump(data,f)


# TOY ENDPOINTS
@app.get("/hello")
def hello():
    return {"messages":"Patient Management System API"}

@app.get("/about")
def about():
    return {"messages":"A fully functional API to manage your patient record"}

# RETRIEVE DATA 
@app.get("/view")
def view():
    data = load_data()
    return data

# RETREIEVE DATA THROUGH ID
@app.get("/view_patient/{patient_id}")
def view_patient(patient_id: str = Path(...,description="Id of the patient in the DB" , example="P001")):
    # load all the patient data
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404 , detail="Not Found")

# SORT DATA
@app.get("/sort_patient")
def sort_patient(sort_by:str = Query(...,description="sort on the basic of height,weigth and Bmi") , order:str = Query("asc",description="sort in ascending and desecing order")):
    valid_field = ["height","weight","Bmi"]
    valid_order = ["asc" , "desc"]
    if sort_by not in valid_field:
        raise HTTPException(status_code=400 , detail=f"Invalid fields select from {valid_field}")
    if order not in valid_order:
        raise HTTPException(status_code=400 , detail=f"Invalid order select from {valid_order}")
    data = load_data()
    sort_order = True if order=="desc" else False
    sorted_data = sorted(data.values() , key=lambda x: x.get(sort_by,0),reverse=sort_order)
    return sorted_data


# Create data and post to DB
@app.post("/create")
def create_patient(patient:Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Patient already present in the DB")
    data[patient.id] = patient.model_dump(exclude=["id"])
    save_data(data)
    return JSONResponse(status_code=201,content={"message": "Patient created successfully"})
