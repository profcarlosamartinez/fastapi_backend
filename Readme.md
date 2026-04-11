# Trabajo Practico Integrador FastAPI

## Ramirez Rodrigo - Comision 2 - UTN

# 📦 Módulo de Movimientos

Este módulo gestiona los movimientos de productos (entradas y salidas) dentro del sistema, permitiendo su creación, consulta y análisis básico.

---

## 🔌 Endpoints

### ➕ Crear movimiento

**POST** `/movimientos/`

Crea un nuevo movimiento de stock.

---

### 📋 Listar movimientos

**GET** `/movimientos/`

Devuelve todos los movimientos registrados.

Permite filtrar por tipo de movimiento mediante query param opcional.

---

### 🔍 Detalle de movimiento

**GET** `/movimientos/{id}`

Retorna la información de un movimiento específico según su ID.

---

### 📊 Dashboard de movimientos

**GET** `/movimientos/dashboard`

Devuelve un resumen general de los movimientos, incluyendo estadísticas básicas del sistema.

---

## 🧠 Notas

- Los datos se almacenan en memoria.
- Se utilizan validaciones con Pydantic y enums para el tipo de movimiento.
- Se crearon instancias de productos para tener al levantar la app
