from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {'message' : 'hello'}

@app.get("/view")
def view():
    patients = load_data()
    return patients

@app.get('/viewpatient/{patient_id}')
def viewpatient(patient_id: str = Path(..., description="ID of the Patient")):
    all_patients = load_data()

    if patient_id in all_patients:
        return all_patients[patient_id]
    raise HTTPException(status_code=404, detail="No patient id is found")
