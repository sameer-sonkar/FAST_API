from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    married:bool
    allergies:List[str]
    contacts:Dict[str,str]
    @model_validator(mode="after")
    def validate_emergency_contact(cls,model):
        if model.age>60 and "emergency" not in model.contacts:
            raise ValueError("Patients older than 60 must have an emergency contact")
        return model



def insert_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")
def update_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("updated")

patient_info={"name":"sameer","email":"abc@hdfc.com","age":21,"weight":58,"married":False,"allergies":["green vegetables","study"],"contacts":{"phone":"1234","email":"sksonkar850@gmail.com"}}
patient1=Patient(**patient_info)
insert_patient(patient1)
update_patient(patient1)
