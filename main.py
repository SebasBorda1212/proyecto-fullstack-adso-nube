"""Punto de entrada principal del backend."""

from database import obtener_estado_conexion
from models import Tarea


def crear_tarea_ejemplo() -> Tarea:
    """Crea una instancia de tarea para verificación básica."""
    return Tarea(id=1, titulo="Configurar pipeline CI en Jenkins")


if __name__ == "__main__":
    estado = obtener_estado_conexion()
    tarea = crear_tarea_ejemplo()
    print(f"Estado DB: {estado} | Tarea: {tarea}")
