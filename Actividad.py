from datetime import datetime
from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz

class Actividad:
    def __init__(self, id_actividad: int, titulo: str, descripcion: str, fecha_limite: str, tipo: str, puntaje_maximo: float):
        self.id_actividad = id_actividad
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha_creacion = datetime.now()
        self.fecha_limite = fecha_limite
        self.tipo = tipo
        self.puntaje_maximo = puntaje_maximo
        self.estado = "Activa"