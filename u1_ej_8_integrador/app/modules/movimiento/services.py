from typing import List, Optional
from .schemas import MovimientoRead, MovimientoCreate, TIPO_MOVIMIENTO, DashboardStats
from ..producto import services as producto_service
from datetime import datetime
from ..producto.services import db_productos

db_movimientos: List[MovimientoRead] = []
id_counter = 1


def crear(data: MovimientoCreate) -> MovimientoRead:
    global id_counter

    impacto = (
        data.cantidad
        if data.tipo_movimiento == TIPO_MOVIMIENTO.ENTRADA
        else -data.cantidad
    )

    producto_actualizado = producto_service.actualizar_stock(data.producto_id, impacto)
    precio_final = (
        data.precio_aplicado
        if data.precio_aplicado is not None
        else producto_actualizado.precio
    )
    total_operacion = precio_final * data.cantidad

    nuevo_movimiento = MovimientoRead(
        id=id_counter,
        producto_nombre=producto_actualizado.nombre,
        precio_aplicado=precio_final,
        total=total_operacion,
        fecha=datetime.now(),
        **data.model_dump(
            exclude={"precio_aplicado"}
        )  # excluyo precio aplicado para que no se pase dos veces
    )

    db_movimientos.append(nuevo_movimiento)

    id_counter += 1
    return nuevo_movimiento


def obtener_todos(
    skip: int, limit: int, movimiento: Optional[TIPO_MOVIMIENTO] = None
) -> List[MovimientoRead]:

    resultados = db_movimientos

    if movimiento:
        resultados = [m for m in db_movimientos if m.tipo_movimiento == movimiento]

    return resultados[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[MovimientoRead]:
    for m in db_movimientos:
        if m.id == id:
            return m
    return None


def obtener_dashboard():
    entradas = [
        m for m in db_movimientos if m.tipo_movimiento == TIPO_MOVIMIENTO.ENTRADA
    ]
    salidas = [m for m in db_movimientos if m.tipo_movimiento == TIPO_MOVIMIENTO.SALIDA]
    monto_total_ventas = sum(m.total for m in salidas)
    monto_total_compras = sum(m.total for m in entradas)

    stats = DashboardStats(
        total_compras_count=len(entradas),
        total_ventas_count=len(salidas),
        monto_total_ventas=monto_total_ventas,
        monto_total_compras=monto_total_compras,
        balance_caja=monto_total_ventas - monto_total_compras,
        variedad_productos=len(db_productos),
        stock_total_actual=sum(p.stock for p in db_productos),
    )

    return stats
