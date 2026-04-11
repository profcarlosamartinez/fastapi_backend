from fastapi import APIRouter, status, HTTPException, Query, Path
from . import schemas, services
from typing import List, Optional

router = APIRouter(prefix="/movimientos", tags=["Movimientos"])


@router.post(
    "/", response_model=schemas.MovimientoRead, status_code=status.HTTP_201_CREATED
)
def crear_movimiento(movimiento: schemas.MovimientoCreate):
    try:
        res = services.crear(movimiento)
        return res
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get(
    "/", response_model=List[schemas.MovimientoRead], status_code=status.HTTP_200_OK
)
def get_movimientos(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=50),
    tipo_movimiento: Optional[schemas.TIPO_MOVIMIENTO] = None,
):
    return services.obtener_todos(skip, limit, tipo_movimiento)


@router.get(
    "/dashboard", response_model=schemas.DashboardStats, status_code=status.HTTP_200_OK
)
def obtener_dashboard():
    return services.obtener_dashboard()


@router.get(
    "/{id}", response_model=schemas.MovimientoRead, status_code=status.HTTP_200_OK
)
def detalle_movimiento(id: int = Path(..., gt=0)):
    movimiento = services.obtener_por_id(id)
    if not movimiento:
        raise HTTPException(status_code=404, detail="Movimiento no encontrado")
    return movimiento
