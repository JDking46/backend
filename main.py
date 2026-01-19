from fastapi import  FastAPI
from db.session import engine,Base
from routers.docters import router as doctors_router
from routers.patient import router as patient_router
from routers.requst import router as help_requests_router
from models.doctor import Doctor
from models.patient import Patient
from models.request import HelpRequest

app =  FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(doctors_router)
app.include_router(patient_router) 
app.include_router(help_requests_router) 

 





 
