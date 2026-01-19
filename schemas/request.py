from datetime import date
from pydantic import BaseModel

class HelpRequestBase(BaseModel):
    patient_id: int
    doctor_id: int
    request_date: date
    problem_description: str | None = None
    status: str | None = None
    

class HelpRequestCreate(HelpRequestBase):
    pass


class HelpRequest(HelpRequestBase):
    request_id: int

    class Config:
        orm_mode = True