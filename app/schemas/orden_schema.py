from datetime import date
from pydantic import BaseModel, Field


class OrdenBase(BaseModel):
    codigo_orden: str = Field(..., min_length=1, max_length=50)
    nombre_persona: str = Field(..., min_length=1, max_length=150)
    tipo_servicio: str = Field(..., min_length=1, max_length=100)
    cantidad_prendas: int = Field(..., gt=0)
    peso_kg: float = Field(..., gt=0)
    fecha_recepcion: date


class OrdenCreate(OrdenBase):
    pass


class OrdenUpdate(BaseModel):
    codigo_orden: str | None = Field(default=None, min_length=1, max_length=50)
    nombre_persona: str | None = Field(default=None, min_length=1, max_length=150)
    tipo_servicio: str | None = Field(default=None, min_length=1, max_length=100)
    cantidad_prendas: int | None = Field(default=None, gt=0)
    peso_kg: float | None = Field(default=None, gt=0)
    fecha_recepcion: date | None = None


class OrdenResponse(OrdenBase):
    id: int

    class Config:
        from_attributes = True