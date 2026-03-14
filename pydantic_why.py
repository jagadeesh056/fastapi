from pydantic import BaseModel 
from typing import List, Dict, Optional

class Patient(BaseModel):
    name: str
    age: int
    city: str = "Hyd"
    contact: Optional[Dict[str, str]]= None
    allergy: List[str]

class Doctor(BaseModel):
    name: str
    edu: float

def insertPatient(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.city)
    print(patient.allergy)
    print(patient.contact)
    print("Inserted")

def updatePatient(patient: Doctor):
    print(patient.name)
    print(patient.edu)
    print("Updated")

patient_info = {"name": "Surya", "age": 55, "conact": {"naam": "dhoni", "exp": "45+"}, "allergy": ['pollen', 'dust']}

patient1 = Patient(**patient_info)
doctor1 = Doctor(name = "Praksh", edu=50.59)
insertPatient(patient1)
# updatePatient(doctor1)


# Type and data validation more complex in below code, so using Pydantic
# def updatePatient(name: str, age: int, city: str):
#     if type(name) == str and type(age) == int:
#         if age < 0:
#             raise TypeError("Age should be >0")
#         else:
#             print(name)
#             print(age)
#             print(city)
#             print("Updated")
#     else:
#         raise TypeError("invalid Type")

# updatePatient("pavan", 30, "RJY")