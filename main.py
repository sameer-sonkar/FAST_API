from fastapi import FastAPI,Path,HTTPException  
import json
app=FastAPI()

def load_data():
    with open("patients.json",'r') as f:
        data=json.load(f)
    return data




@app.get("/")
def hello():
    return {"msg":"patient management system api"}


@app.get("/about")
def about():
    return {"msg":"a fully functional api for the management."}

@app.get("/view")
def view():
    data=load_data()
    return data

@app.get('/patient/{patient_id}')
def patient(patient_id:str=Path(...,description="ID of the patient in the DB",example="P001")):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="patient not found")

