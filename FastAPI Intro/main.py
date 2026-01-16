from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"meassage":"Hello World"}

@app.get("/about")
def about():
    return {"messages":"Moiz was here to have fun"}