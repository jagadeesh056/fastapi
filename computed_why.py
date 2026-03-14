from pydantic import computed_field, BaseModel

class Patient(BaseModel):
    height: float
    weight: float

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height ** 2),2)
        return bmi


def calc_bmi(params: Patient):
    print(params.height)
    print(params.weight)
    print("BMI", params.bmi)
    print("Calculated the BMI")

patient1 = Patient(height=1.68, weight= 72)
calc_bmi(patient1)
