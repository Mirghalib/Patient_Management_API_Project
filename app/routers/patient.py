from fastapi import APIRouter
from app.models.patient import Patient
import app.services.filehandling as fh
import json

patient_router = APIRouter(prefix="/api/patient", tags=["Patient"])

@patient_router.post("")
def save_data(patient:Patient):
    patients = fh.read()
    patients.append(patient.model_dump())
    fh.write(patients)
    return patient

@patient_router.get("")
def get_data():
    read = fh.read()
    return read

@patient_router.put("/{id}")
def updated_data(id : int, data : Patient):
    check = False
    patient_data = fh.read()
    if len(patient_data) > id >= 0:
        check = True
        patient_data[id] = data.model_dump()
        fh.write(patient_data)
    message = "Record Updated" if check else "Record not found"
    return {
        "message" : message
    }

@patient_router.delete("/{id}")
def delete_data(id : int):
    check = False
    patient_data = fh.read()
    if len(patient_data) > id >= 0:
        check = True
        patient_data.pop(id)
        fh.write(patient_data)
    message = "Record Deleted" if check else "Record not found"
    return {
        "message" : message
    }

@patient_router.get("/search/{id}")
def search_data(id:int):
    patient_data = fh.read()
    if len(patient_data) > id >=0:
        return {
            "message" : "Patient Details",
            "data" : patient_data[id]
        }
    return {
        "message" : "Record Not Found"
    }

@patient_router.get("/{name}")
def search_data_by_name(name : str):
    result = []
    patient_data = fh.read()
    for patient in patient_data:
        if patient["name"].lower() == name.lower():
            result.append(patient)
    return {
            "data" : result
        }
    

@patient_router.get("/starts_with/{letter}")
def search_patient(letter: str):
    patient_data = fh.read()
    result = []
    for patient in patient_data:
        if patient["name"].lower().startswith(letter.lower()):
            result.append(patient)

    return {
        "count": len(result),
        "data": result
    }