from datetime import datetime
from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz
from Calificacion import Calificacion

class Entrega:
    def __init__(self, id_entrega: int, archivo: str, observaciones: str = ""):
        self.id_entrega = id_entrega
        self.fecha_entrega = datetime.now()
        self.archivo = archivo
        self.observaciones = observaciones
        self.estado = "Entregado"
        self.calificacion = None

    def agregar_calificacion(self, calificacion: Calificacion):
        self.calificacion = calificacion
        self.estado = "Calificado"
