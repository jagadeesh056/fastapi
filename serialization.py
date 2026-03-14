from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str = None
    pin: int

class Contact(BaseModel):
    name: str
    age: int 
    address: Address

address_dict = {"city": "RJY", "state": "Andhra", "pin": "562546"}
address1 = Address(**address_dict)
contact_dict = {"name": "suraj", "age": 55, "address": address1}
contact1 = Contact(**contact_dict)

temp1 = contact1.model_dump()
temp2 = contact1.model_dump_json()
temp3 = contact1.model_dump(exclude="name")
temp4 = contact1.model_dump(include=["age", "name"])
temp5 = contact1.model_dump(exclude_unset=True)
print(temp5)
print(type(temp2))
