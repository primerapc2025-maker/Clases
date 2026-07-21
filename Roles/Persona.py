from datetime import datetime

class Persona:
    def __init__(self, id_persona: int, nombre: str, documento: str, correo: str, telefono: str):
        self.id_persona = id_persona
        self.nombre = nombre
        self.documento = documento
        self.correo = correo
        self.telefono = telefono
        self.fecha_registro = datetime.now()
    