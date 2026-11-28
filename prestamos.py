"""Biblioteca: funciones para manejar los préstamos de libros.

Cada préstamo es un diccionario como este:

    {
        "id": 1,
        "libro_id": "L7",
        "usuario": "Ana Quispe",
        "fecha_prestamo": date(2026, 11, 2),
        "fecha_limite": date(2026, 11, 16),
        "devuelto": None,        # fecha de devolución, o None si sigue prestado
        "renovado": False,
    }

Todas las fechas son datetime.date. El dinero se maneja en céntimos
(enteros): 50 céntimos son S/ 0.50.
"""

from datetime import timedelta

PLAZO_DIAS = 14
MULTA_POR_DIA = 50  # céntimos
MULTA_MAXIMA = 1000  # céntimos
MAX_PRESTAMOS_ACTIVOS = 3


def prestar(prestamos, libro_id, usuario, hoy):
    """Registra un préstamo nuevo al final de la lista y lo devuelve.

    Reglas:
    - Se quitan los espacios del inicio y del final del usuario.
    - Si el usuario queda vacío: ValueError("El usuario no puede estar vacío").
    - Si el libro sigue prestado (tiene un préstamo sin devolver):
      ValueError("El libro L7 ya está prestado") (con el id del libro).
    - Si el usuario ya tiene 3 préstamos sin devolver:
      ValueError("El usuario ya tiene 3 préstamos activos").
    - El id es el id más alto de la lista + 1 (1 si la lista está vacía).
    - fecha_limite = hoy + 14 días; devuelto = None; renovado = False.
    """
    usuario = usuario.strip()
    if usuario == "":
        raise ValueError("El usuario no puede estar vacío")

    activos_del_usuario = 0
    for prestamo in prestamos:
        if prestamo["devuelto"] is not None:
            continue
        if prestamo["libro_id"] == libro_id:
            raise ValueError(f"El libro {libro_id} ya está prestado")
        if prestamo["usuario"] == usuario:
            activos_del_usuario += 1
    if activos_del_usuario >= MAX_PRESTAMOS_ACTIVOS:
        raise ValueError(f"El usuario ya tiene {MAX_PRESTAMOS_ACTIVOS} préstamos activos")

    id_mayor = 0
    for prestamo in prestamos:
        if prestamo["id"] > id_mayor:
            id_mayor = prestamo["id"]

    prestamo_nuevo = {
        "id": id_mayor + 1,
        "libro_id": libro_id,
        "usuario": usuario,
        "fecha_prestamo": hoy,
        "fecha_limite": hoy + timedelta(days=PLAZO_DIAS),
        "devuelto": None,
        "renovado": False,
    }
    prestamos.append(prestamo_nuevo)
    return prestamo_nuevo


def dias_de_atraso(fecha_limite, fecha_devolucion):
    """Devuelve cuántos días de atraso tiene una devolución.

    0 si se devuelve en la fecha límite o antes; si no, los días
    transcurridos después de la fecha límite (límite día 10,
    devolución día 11 -> 1).
    """
    if fecha_devolucion <= fecha_limite:
        return 0
    return (fecha_devolucion - fecha_limite).days


def devolver(prestamos, id_prestamo, fecha):
    """Registra la devolución del préstamo y lo devuelve.

    Reglas:
    - Si no existe un préstamo con ese id: ValueError con el mensaje
      "No existe el préstamo 7" (con el id que se pidió).
    - Si el préstamo ya fue devuelto: ValueError con el mensaje
      "El préstamo 7 ya fue devuelto".
    - Si no, guarda la fecha en "devuelto".
    """
    for prestamo in prestamos:
        if prestamo["id"] == id_prestamo:
            if prestamo["devuelto"] is not None:
                raise ValueError(f"El préstamo {id_prestamo} ya fue devuelto")
            prestamo["devuelto"] = fecha
            return prestamo
    raise ValueError(f"No existe el préstamo {id_prestamo}")


def calcular_multa(prestamo):
    """Devuelve la multa del préstamo, en céntimos.

    Reglas:
    - Si el préstamo no ha sido devuelto: ValueError con el mensaje
      "El préstamo 7 no ha sido devuelto".
    - La multa es 50 céntimos por cada día de atraso (usa dias_de_atraso),
      con un máximo de 1000 céntimos (S/ 10.00).
    """
    if prestamo["devuelto"] is None:
        raise ValueError(f"El préstamo {prestamo['id']} no ha sido devuelto")
    multa = dias_de_atraso(prestamo["fecha_limite"], prestamo["devuelto"]) * MULTA_POR_DIA
    if multa > MULTA_MAXIMA:
        multa = MULTA_MAXIMA
    return multa


def renovar(prestamos, id_prestamo, hoy):
    """Extiende el plazo del préstamo una sola vez y lo devuelve. (OPCIONAL)

    Reglas:
    - Si no existe un préstamo con ese id: ValueError con el mensaje
      "No existe el préstamo 7".
    - Si ya fue devuelto: ValueError("El préstamo 7 ya fue devuelto").
    - Si ya se renovó antes: ValueError("El préstamo 7 ya se renovó una vez").
    - Si está vencido (hoy es posterior a la fecha límite):
      ValueError("El préstamo 7 está vencido y no se puede renovar").
    - La nueva fecha límite es la fecha límite anterior + 7 días (no hoy + 7),
      y renovado pasa a True.
    """
    for prestamo in prestamos:
        if prestamo["id"] == id_prestamo:
            if prestamo["devuelto"] is not None:
                raise ValueError(f"El préstamo {id_prestamo} ya fue devuelto")
            if prestamo["renovado"]:
                raise ValueError(f"El préstamo {id_prestamo} ya se renovó una vez")
            if hoy > prestamo["fecha_limite"]:
                raise ValueError(f"El préstamo {id_prestamo} está vencido y no se puede renovar")
            prestamo["fecha_limite"] = prestamo["fecha_limite"] + timedelta(days=7)
            prestamo["renovado"] = True
            return prestamo
    raise ValueError(f"No existe el préstamo {id_prestamo}")
