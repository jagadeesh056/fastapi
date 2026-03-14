from fastapi import FastAPI, Path, HTTPException, Query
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

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description = "Sort on basis of height,weight or BMI"), order: str=Query('asc', description='sort in aasc or dsc order')):
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order')
    data = load_data()

    sort_order = True if order == 'desc' else False
    
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data
