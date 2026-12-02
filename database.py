"""Módulo de configuración base de datos del proyecto."""


def obtener_estado_conexion() -> dict:
    """Retorna el estado simulado de conexión a la base de datos."""
    return {"conectado": True, "motor": "sqlite"}
