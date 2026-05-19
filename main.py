from fastapi import FastAPI
from app.database import create_db_and_tables
from app.routers import rrhh_routes

app = FastAPI(
    title="Sistema de RRHH",
    description="API CRUD para gestión de personal y nóminas",
    version="1.0.1"
)

# Al iniciar la app, creamos las tablas [cite: 10]
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(rrhh_routes.router)

@app.get("/")
def home():
    return {"message": "API de RRHH activa. Ve a /docs para la documentación."}