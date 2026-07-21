from .Persona import Persona

class Aprendiz(Persona):
    def __init__(self, id_persona: int, nombre: str, documento: str, correo: str, telefono: str, id_aprendiz: int, ficha: str, programa_formacion: str):
        super().__init__(id_persona, nombre, correo, documento, telefono)
        self.id_aprendiz = id_aprendiz
        self.ficha = ficha
        self.programa_formacion = programa_formacion
        self.estado = "Activo"