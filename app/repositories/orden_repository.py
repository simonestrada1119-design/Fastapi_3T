from sqlalchemy.orm import Session
from app.models.orden import OrdenLavanderia
from app.schemas.orden_schema import OrdenCreate, OrdenUpdate


class OrdenRepository:
    def __init__(self, db: Session):
        self.db = db

    def crear(self, orden_data: OrdenCreate) -> OrdenLavanderia:
        nueva_orden = OrdenLavanderia(**orden_data.model_dump())
        self.db.add(nueva_orden)
        self.db.commit()
        self.db.refresh(nueva_orden)
        return nueva_orden

    def obtener_todas(self, tipo_servicio: str | None = None) -> list[OrdenLavanderia]:
        query = self.db.query(OrdenLavanderia)
        if tipo_servicio:
            query = query.filter(OrdenLavanderia.tipo_servicio.ilike(f"%{tipo_servicio}%"))
        return query.all()

    def obtener_por_id(self, orden_id: int) -> OrdenLavanderia | None:
        return self.db.query(OrdenLavanderia).filter(OrdenLavanderia.id == orden_id).first()

    def obtener_por_codigo(self, codigo_orden: str) -> OrdenLavanderia | None:
        return (
            self.db.query(OrdenLavanderia)
            .filter(OrdenLavanderia.codigo_orden == codigo_orden)
            .first()
        )

    def actualizar(self, orden: OrdenLavanderia, datos_actualizados: OrdenUpdate) -> OrdenLavanderia:
        cambios = datos_actualizados.model_dump(exclude_unset=True)
        for campo, valor in cambios.items():
            setattr(orden, campo, valor)
        self.db.commit()
        self.db.refresh(orden)
        return orden

    def eliminar(self, orden: OrdenLavanderia) -> None:
        self.db.delete(orden)
        self.db.commit()