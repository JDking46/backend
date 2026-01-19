from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.doctors import DoctorCreate, Doctor
from dependency import get_db
from models.doctor import Doctor as DoctorModel
from models.request import HelpRequest as HelpRequestModel


router = APIRouter(prefix="/doctors", tags=["doctors"])


@router.post("/{doctor_id}", response_model=Doctor)
def create_doctor(doctor_in: DoctorCreate, db: Session = Depends(get_db)):
    doctor = DoctorModel(**doctor_in.dict())
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor


@router.get("/", response_model=list[Doctor])
def list_doctors(db: Session = Depends(get_db)):
    return db.query(DoctorModel).all()




@router.get("/{doctor_id}", response_model=Doctor)
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(DoctorModel).filter(DoctorModel.doctor_id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor




@router.put("/doctors/{doctor_id}", response_model=Doctor)
def update_doctor(doctor_id: int, data: DoctorCreate, db: Session = Depends(get_db)):
    doctor = db.query(DoctorModel).filter(DoctorModel.doctor_id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    for key, value in data.dict(exclude_unset=True).items(): 
        setattr(doctor, key, value)

    db.commit()
    db.refresh(doctor)
    return doctor

@router.delete("/{doctor_id}", status_code=204)
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(DoctorModel).filter(DoctorModel.doctor_id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    # Prevent deleting a doctor who has existing help requests
    existing = db.query(HelpRequestModel).filter(HelpRequestModel.doctor_id == doctor_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Cannot delete doctor with existing help requests")

    db.delete(doctor)
    db.commit()
    return
 