from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class TIPO_MOVIMIENTO(Enum):
    ENTRADA = "Entrada"
    SALIDA = "Salida"
    AJUSTE = "Ajuste"


class MovimientoBase(BaseModel):
    producto_id: int
    tipo_movimiento: TIPO_MOVIMIENTO
    cantidad: int = Field(ge=1)
    detalle: Optional[str]


class MovimientoCreate(MovimientoBase):
    precio_aplicado: Optional[float] = Field(ge=0, default=None)


class MovimientoRead(MovimientoBase):
    id: int
    producto_nombre: str
    precio_aplicado: float
    total: float
    fecha: datetime


class DashboardStats(BaseModel):
    total_compras_count: int  # cantidad de movimientos de entrada
    total_ventas_count: int  # cantidad de movimientos de salida
    monto_total_ventas: float  # suma de de salidas
    monto_total_compras: float  # suma de entradas
    balance_caja: float  # balance entrada/salida
    variedad_productos: int
    stock_total_actual: int  # poductos fisicos total
