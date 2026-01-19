from pydantic import BaseModel

class DoctorBase(BaseModel):
    name: str
    email: str
    specialization: str | None = None
    hospital_name: str | None = None
    availability: str 
    phone: str 

class DoctorCreate(DoctorBase):
    password: str

class Doctor(DoctorBase):
    doctor_id: int

    class Config:
        orm_mode = True