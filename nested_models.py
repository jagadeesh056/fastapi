from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str 
    pin: int

class Contact(BaseModel):
    name: str
    age: int 
    address: Address

address_dict = {"city": "RJY", "state": "Andhra", "pin": "562546"}
address1 = Address(**address_dict)
contact1 = {"name": "suraj", "age": 55, "address": address1}


def contact(params: Contact):
    print(params.name)
    print(params.age)
    print(params.address)
    print(params.address.city)
    print(params.address.pin)

patient1 = Contact(**contact1)
contact(patient1)

