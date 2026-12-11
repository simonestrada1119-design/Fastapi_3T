from sqlalchemy import Column, Date, Float, Integer, String
from app.database.conexion import Base


class OrdenLavanderia(Base):
    __tablename__ = "ordenes_lavanderia"

    id = Column(Integer, primary_key=True, index=True)
    codigo_orden = Column(String(50), unique=True, nullable=False, index=True)
    nombre_persona = Column(String(150), nullable=False)
    tipo_servicio = Column(String(100), nullable=False, index=True)
    cantidad_prendas = Column(Integer, nullable=False)
    peso_kg = Column(Float, nullable=False)
    fecha_recepcion = Column(Date, nullable=False)