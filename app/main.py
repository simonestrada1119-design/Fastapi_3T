from fastapi import FastAPI
from app.database.conexion import Base, engine
from app.models import orden, usuario  # noqa: F401 - Necesario para registrar modelos en Base.metadata
from app.routes import ordenes, usuarios

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Gestión de Lavandería y Usuarios",
    description="API REST desarrollada con FastAPI, SQLAlchemy y PostgreSQL en Neon (Ejercicio 23).",
    version="1.0.0",
)


@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "mensaje": "API de Gestión de Lavandería activa",
        "documentacion": "/docs",
    }


app.include_router(ordenes.router)
app.include_router(usuarios.router)