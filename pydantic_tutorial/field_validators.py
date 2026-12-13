from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    married:bool
    allergies:List[str]
    contacts:Dict[str,str]
    @field_validator("email")
    @classmethod
    def email_validator(cls,value):
        valid_domain=["hdfc.com","icici.com"]
        domain_name=value.split("@")[-1]

        if domain_name not in valid_domain:
            raise ValueError("not a valid domain")
        return value
    @field_validator("name")
    @classmethod
    def transform_name(cls,value):
        return value.upper()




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
