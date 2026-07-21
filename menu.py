from Roles.Persona import Persona
from Roles.instrutor import Instructor
from Roles.aprendiz import Aprendiz
from Actividad import Actividad
from AsignacionActividad import AsignacionActividad
from Calificacion import Calificacion
from Entrega import Entrega
from Reportes import Reporte

class SistemaSENA:
    def __init__(self):
        self.aprendices = []
        self.instructores = []
        self.actividades = []
        self.asignaciones = []

    def iniciar(self):
        while True:
            print("\n===========================================")
            print("   SISTEMA DE GESTIÓN Y SEGUIMIENTO (SENA)   ")
            print("="*45)
            print("1. Registrar Aprendiz")
            print("2. Registrar Instructor")
            print("3. Crear Actividad")
            print("4. Asignar Actividad a Aprendiz")
            print("5. Registrar Entrega (Aprendiz)")
            print("6. Calificar Entrega (Instructor)")
            print("7. Consultar Reporte de Cumplimiento")
            print("8. Salir")
            
            opcion = input("\nSeleccione una opción (1-8): ").strip()

            if opcion == "1":
                self.registrar_aprendiz()
            elif opcion == "2":
                self.registrar_instructor()
            elif opcion == "3":
                self.crear_actividad()
            elif opcion == "4":
                self.asignar_actividad()
            elif opcion == "5":
                self.registrar_entrega()
            elif opcion == "6":
                self.calificar_entrega()
            elif opcion == "7":
                Reporte.generar_reporte_cumplimiento(self.asignaciones)
            elif opcion == "8":
                print("\n¡Hasta luego! Saliendo del sistema...")
                break
            else:
                print("\n Opción inválida, intente de nuevo.")

    def registrar_aprendiz(self):
        print("\n--- REGISTRO DE APRENDIZ ---")
        doc = input("Documento de identidad: ")
        nombre = input("Nombre completo: ")
        correo = input("Correo electrónico: ")
        tel = input("Teléfono: ")
        ficha = input("Número de Ficha: ")
        prog = input("Programa de formación: ")

        id_p = len(self.aprendices) + 1
        aprendiz = Aprendiz(id_p, nombre, doc, correo, tel, id_p, ficha, prog)
        self.aprendices.append(aprendiz)
        print(f" Aprendiz '{nombre}' registrado correctamente.")

    def registrar_instructor(self):
        print("\n--- REGISTRO DE INSTRUCTOR ---")
        doc = input("Documento de identidad: ")
        nombre = input("Nombre completo: ")
        correo = input("Correo electrónico: ")
        tel = input("Teléfono: ")
        esp = input("Especialidad: ")

        id_p = len(self.instructores) + 1
        instructor = Instructor(id_p, nombre, doc, correo, tel, id_p, esp)
        self.instructores.append(instructor)
        print(f" Instructor '{nombre}' registrado correctamente.")

    def crear_actividad(self):
        print("\n--- CREAR ACTIVIDAD DE APRENDIZAJE ---")
        titulo = input("Título de la actividad: ")
        desc = input("Descripción: ")
        tipo = input("Tipo (Taller/Examen/Proyecto): ")
        limite = input("Fecha límite (AAAA-MM-DD): ")
        puntaje = float(input("Puntaje máximo (ej. 100): "))

        id_act = len(self.actividades) + 1
        actividad = Actividad(id_act, titulo, desc, limite, tipo, puntaje)
        self.actividades.append(actividad)
        print(f" Actividad '{titulo}' creada con éxito.")

    def asignar_actividad(self):
        print("\n--- ASIGNAR ACTIVIDAD ---")
        if not self.aprendices or not self.actividades:
            print(" Debe tener al menos un aprendiz y una actividad registrada.")
            return

        print("\nAprendices disponibles:")
        for i, ap in enumerate(self.aprendices):
            print(f" [{i+1}] {ap.nombre} - Doc: {ap.documento}")

        idx_ap = int(input("Seleccione número de aprendiz: ")) - 1

        print("\nActividades disponibles:")
        for i, act in enumerate(self.actividades):
            print(f" [{i+1}] {act.titulo}")

        idx_act = int(input("Seleccione número de actividad: ")) - 1

        aprendiz = self.aprendices[idx_ap]
        actividad = self.actividades[idx_act]

        id_asig = len(self.asignaciones) + 1
        asignacion = AsignacionActividad(id_asig, actividad, aprendiz, actividad.fecha_limite)
        self.asignaciones.append(asignacion)
        print(f" Actividad '{actividad.titulo}' asignada a {aprendiz.nombre}.")

    def registrar_entrega(self):
        print("\n--- REGISTRAR ENTREGA DE APRENDIZ ---")
        if not self.asignaciones:
            print(" No hay asignaciones pendientes.")
            return

        print("\nAsignaciones encontradas:")
        for i, asig in enumerate(self.asignaciones):
            estado = "Entregado" if asig.entrega else "Pendiente"
            print(f" [{i+1}] {asig.aprendiz.nombre} | Tarea: {asig.actividad.titulo} | Estado: {estado}")

        idx = int(input("Seleccione el número de la asignación a responder: ")) - 1
        asig = self.asignaciones[idx]

        archivo = input("Nombre o enlace del archivo adjunto (ej. solucion.pdf): ")
        obs = input("Comentarios opcionales sobre la entrega: ")

        id_ent = len(self.asignaciones)
        asig.entrega = Entrega(id_ent, archivo, obs)
        asig.estado = "Entregado"
        print(" Entrega subida exitosamente.")

    def calificar_entrega(self):
        print("\n--- CALIFICAR ENTREGA (INSTRUCTOR) ---")
        
        pendientes = [a for a in self.asignaciones if a.entrega and not a.entrega.calificacion]

        if not pendientes:
            print(" No hay entregas pendientes por calificar.")
            return

        for i, asig in enumerate(pendientes):
            print(f" [{i+1}] Aprendiz: {asig.aprendiz.nombre} | Archivo: {asig.entrega.archivo}")

        idx = int(input("Seleccione la entrega a calificar: ")) - 1
        asig_sel = pendientes[idx]

        nota = float(input(f"Puntuación (Máx {asig_sel.actividad.puntaje_maximo}): "))
        obs = input("Observaciones / Retroalimentación: ")

        id_cal = 1
        calificacion = Calificacion(id_cal, nota, obs)
        asig_sel.entrega.agregar_calificacion(calificacion)
        print(" Calificación registrada con éxito.")
