from pydantic import BaseModel
from typing import List,Dict,Optional,EmailStr,Field,Annotated
class Patient(BaseModel):
    name:str=Annotated(str,Field(max_length=50,title="Name of the Patient",description="Give the name of the patient in less than 50 chars please",example=["Sameer","Yash","Jignesh"]))
    email:EmailStr
    age:int=Field(gt=0,lt=60)
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Annotated[bool,Field(default=False,description="Is the patient married or not")]
    allergies:Optional[List[str]]=Field(max_length=50)
    contacts:Dict[str,str]
def insert_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("patient data has inserted")
def update_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("patient data has updated")
patient_info={"name":"sameer","email":"abc@gmail.com","age":21,"weight":58,"married":False,"allergies":["green vegetables","study"],"contacts":{"phone":"1234","email":"sksonkar850@gmail.com"}}
patient1=Patient(**patient_info)
insert_patient(patient1)
update_patient(patient1)


