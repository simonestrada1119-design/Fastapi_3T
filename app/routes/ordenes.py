from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database.conexion import get_db
from app.schemas.orden_schema import OrdenCreate, OrdenResponse, OrdenUpdate
from app.services.orden_service import OrdenService

router = APIRouter(prefix="/ordenes", tags=["Órdenes de Lavandería"])


@router.post("/", response_model=OrdenResponse, status_code=status.HTTP_201_CREATED)
def crear_orden(orden: OrdenCreate, db: Session = Depends(get_db)):
    return OrdenService(db).crear_orden(orden)


@router.get("/", response_model=list[OrdenResponse])
def listar_ordenes(
    tipo_servicio: str | None = Query(default=None, description="Filtrar por tipo de servicio"),
    db: Session = Depends(get_db),
):
    return OrdenService(db).listar_ordenes(tipo_servicio=tipo_servicio)


@router.get("/{orden_id}", response_model=OrdenResponse)
def obtener_orden(orden_id: int, db: Session = Depends(get_db)):
    return OrdenService(db).obtener_orden(orden_id)


@router.put("/{orden_id}", response_model=OrdenResponse)
def actualizar_orden(orden_id: int, datos: OrdenUpdate, db: Session = Depends(get_db)):
    return OrdenService(db).actualizar_orden(orden_id, datos)


@router.delete("/{orden_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_orden(orden_id: int, db: Session = Depends(get_db)):
    OrdenService(db).eliminar_orden(orden_id)