from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz

class ProgramaFormacion:
    def __init__(self, id_programa: int, nombre: str, descripcion: str):
        self.id_programa = id_programa
        self.nombre = nombre
        self.descripcion = descripcion