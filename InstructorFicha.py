from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz
from Ficha import Ficha

class InstructorFicha:
    def __init__(self, id_instructor_ficha: int, instructor: Instructor, ficha: Ficha, rol: str):
        self.id_instructor_ficha = id_instructor_ficha
        self.instructor = instructor
        self.ficha = ficha
        self.rol = rol
