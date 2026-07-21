from datetime import datetime
from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz


class Calificacion:
    def __init__(self, id_calificacion: int, puntuacion: float, observaciones: str):
        self.id_calificacion = id_calificacion
        self.puntuacion = puntuacion
        self.observaciones = observaciones
        self.fecha_calificacion = datetime.now()