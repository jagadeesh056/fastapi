from pydantic import BaseModel, EmailStr, Field, AnyUrl, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=20, title="Name of patient", description="Write your name", examples=["amit", "Nitsih"])]
    age: int = Field(gt=0)
    city: Annotated[str, Field(default="HYD", title="Ur city name", )]
    email: Optional[EmailStr]
    contact: Optional[Dict[str, str]]= None
    allergy: List[str]
    linkedin: AnyUrl

    @field_validator('name')
    @classmethod
    def capital_names(cls, value):
        return value.upper()

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        default_values = ['axis.com', 'kotak.com']
        domain = value.split("@")[-1]
        if domain not in default_values:
            raise TypeError("use kotak or axis mails")
        return value
    
    @field_validator('age')     #As after is used, it is filed validator comes in to play after type coercion
    @classmethod
    def age_validator(cls, value):
        if 0 < value < 120:
            return value
        raise TypeError("Value should be between 0 and 30")    
    

    @model_validator(mode="after")
    def validate_emergency_num(cls, model):
        if model.age >60 and 'emergency' not in model.contact:
            raise TypeError("Patient >60 age must have emergency number")
        return model



class Doctor(BaseModel):
    name: str
    edu: float

def insertPatient(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.city)
    print(patient.allergy)
    print(patient.email)
    print(patient.contact)
    print(patient.linkedin)
    print("Inserted")

def updatePatient(patient: Doctor):
    print(patient.name)
    print(patient.edu)
    print("Updated")

patient_info = {"name": "Surlllya", "age": "65", "linkedin": "https://emalinkedin.com", "email": "ema@axis.com", "contact": {"naam": "dhoni", "exp": "45+"}, "allergy": ['pollen', 'dust']}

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