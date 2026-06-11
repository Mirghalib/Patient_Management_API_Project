from fastapi import FastAPI
from app.routers.patient import patient_router

app = FastAPI()
app.include_router(patient_router)