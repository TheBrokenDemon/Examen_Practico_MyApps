"""Guarda y carga la lista de préstamos en prestamos.json.

Este archivo viene listo: no necesitas modificarlo.
"""

import json
from datetime import date
from pathlib import Path

RUTA = Path(__file__).resolve().parent / "prestamos.json"
CAMPOS_FECHA = ("fecha_prestamo", "fecha_limite", "devuelto")


def cargar(ruta=RUTA):
    """Devuelve la lista de préstamos guardada (lista vacía si no hay archivo)."""
    ruta = Path(ruta)
    if not ruta.exists():
        return []
    prestamos = json.loads(ruta.read_text(encoding="utf-8"))
    for prestamo in prestamos:
        for campo in CAMPOS_FECHA:
            if prestamo.get(campo):
                prestamo[campo] = date.fromisoformat(prestamo[campo])
    return prestamos


def guardar(prestamos, ruta=RUTA):
    """Guarda la lista de préstamos en formato JSON (fechas como AAAA-MM-DD)."""
    copia = []
    for prestamo in prestamos:
        fila = dict(prestamo)
        for campo in CAMPOS_FECHA:
            if isinstance(fila.get(campo), date):
                fila[campo] = fila[campo].isoformat()
        copia.append(fila)
    texto = json.dumps(copia, ensure_ascii=False, indent=2)
    Path(ruta).write_text(texto + "\n", encoding="utf-8")
