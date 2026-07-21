from datetime import datetime
from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz
from Actividad import Actividad

class AsignacionActividad:
    def __init__(self, id_asignacion: int, actividad: Actividad, aprendiz: Aprendiz, fecha_limite_entrega: str):
        self.id_asignacion = id_asignacion
        self.actividad = actividad
        self.aprendiz = aprendiz
        self.fecha_asignacion = datetime.now()
        self.fecha_limite_entrega = fecha_limite_entrega
        self.estado = "Pendiente"
        self.entrega = None 