"""Reporte de préstamos de ejemplo. Ejecútalo con: python reporte.py

Registra unos préstamos de ejemplo, procesa las devoluciones con tus
funciones de prestamos.py y muestra una tabla en la terminal. Mientras una
función no esté implementada, su columna muestra "pendiente".

Este archivo viene listo: no necesitas modificarlo.
"""

import sys
from datetime import date

import catalogo
import prestamos as biblioteca

# Datos ficticios: (libro, usuario, fecha del préstamo, fecha de devolución o None).
EJEMPLOS = [
    ("L1", "Ana Quispe", date(2026, 11, 2), date(2026, 11, 13)),
    ("L2", "Lucía Mamani", date(2026, 11, 2), date(2026, 11, 16)),
    ("L3", "Carlos Huamán", date(2026, 11, 2), date(2026, 11, 17)),
    ("L4", "Rosa Condori", date(2026, 10, 5), date(2026, 11, 20)),
    ("L5", "Diego Flores", date(2026, 11, 20), None),
]

PENDIENTE = "pendiente"


def soles(centimos):
    return f"S/ {centimos // 100}.{centimos % 100:02d}"


def procesar():
    """Devuelve las filas del reporte: (usuario, límite, devolución, días, multa)."""
    prestamos = []
    filas = []
    for libro_id, usuario, fecha_prestamo, fecha_devolucion in EJEMPLOS:
        prestamo = biblioteca.prestar(prestamos, libro_id, usuario, fecha_prestamo)
        dias = multa = "—"
        if fecha_devolucion is not None:
            try:
                biblioteca.devolver(prestamos, prestamo["id"], fecha_devolucion)
            except NotImplementedError:
                dias = multa = PENDIENTE
            else:
                dias = str(biblioteca.dias_de_atraso(prestamo["fecha_limite"], prestamo["devuelto"]))
                try:
                    multa = soles(biblioteca.calcular_multa(prestamo))
                except NotImplementedError:
                    multa = PENDIENTE
        devolucion = fecha_devolucion.isoformat() if fecha_devolucion else "sin devolver"
        filas.append((usuario, prestamo["fecha_limite"].isoformat(), devolucion, dias, multa))
    return prestamos, filas


def imprimir(filas):
    titulos = ("Usuario", "Fecha límite", "Devolución", "Días de atraso", "Multa")
    anchos = [max(len(str(fila[i])) for fila in [titulos, *filas]) for i in range(len(titulos))]
    linea = "  ".join("-" * ancho for ancho in anchos)
    print("  ".join(t.ljust(a) for t, a in zip(titulos, anchos)))
    print(linea)
    for fila in filas:
        print("  ".join(str(c).ljust(a) for c, a in zip(fila, anchos)))


def main():
    # Avoid crashes on Windows consoles with legacy code pages.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    prestamos, filas = procesar()
    imprimir(filas)
    catalogo.guardar(prestamos)
    print(f"\nSe guardaron {len(prestamos)} préstamos en prestamos.json")


if __name__ == "__main__":
    main()
