from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.orden_repository import OrdenRepository
from app.schemas.orden_schema import OrdenCreate, OrdenUpdate


class OrdenService:
    def __init__(self, db: Session):
        self.repo = OrdenRepository(db)

    def crear_orden(self, orden_data: OrdenCreate):
        existente = self.repo.obtener_por_codigo(orden_data.codigo_orden)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe una orden registrada con ese código.",
            )
        return self.repo.crear(orden_data)

    def listar_ordenes(self, tipo_servicio: str | None = None):
        return self.repo.obtener_todas(tipo_servicio=tipo_servicio)

    def obtener_orden(self, orden_id: int):
        orden = self.repo.obtener_por_id(orden_id)
        if not orden:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Orden de lavandería no encontrada.",
            )
        return orden

    def actualizar_orden(self, orden_id: int, datos: OrdenUpdate):
        orden = self.obtener_orden(orden_id)
        if datos.codigo_orden and datos.codigo_orden != orden.codigo_orden:
            duplicada = self.repo.obtener_por_codigo(datos.codigo_orden)
            if duplicada:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Ese código de orden ya está en uso.",
                )
        return self.repo.actualizar(orden, datos)

    def eliminar_orden(self, orden_id: int):
        orden = self.obtener_orden(orden_id)
        self.repo.eliminar(orden)