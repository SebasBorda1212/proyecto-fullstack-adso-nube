"""Modelos de datos del proyecto."""

from dataclasses import dataclass


@dataclass
class Tarea:
    """Representa una tarea dentro del sistema."""

    id: int
    titulo: str
    completada: bool = False
