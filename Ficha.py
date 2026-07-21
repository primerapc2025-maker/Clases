from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz

class Ficha:
    def __init__(self, id_ficha: int, codigo: str, numero: str, fecha_inicio: str, fecha_fin: str):
        self.id_ficha = id_ficha
        self.codigo = codigo
        self.numero = numero
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.estado = "En ejecución"