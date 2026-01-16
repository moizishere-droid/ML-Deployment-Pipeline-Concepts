from fastapi import FastAPI , Path , HTTPException , Query
import json

app = FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data

@app.get("/hello")
def hello():
    return {"messages":"Patient Management System API"}

@app.get("/about")
def about():
    return {"messages":"A fully functional API to manage your patient record"}

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("/view_patient/{patient_id}")
def view_patient(patient_id: str = Path(...,description="Id of the patient in the DB" , example="P001")):
    # load all the patient data
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404 , detail="Not Found")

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
