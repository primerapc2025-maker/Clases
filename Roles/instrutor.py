from .Persona import Persona

class Instructor(Persona):
    def __init__(self, id_persona: int, nombre: str, documento: str, correo: str, telefono: str, id_instructor: int, especialidad: str):
        super().__init__(id_persona, nombre, correo, documento, telefono)
        self.id_instructor = id_instructor
        self.especialidad = especialidad
        self.estado = "Activo"