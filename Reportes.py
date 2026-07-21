class Reporte:
    @staticmethod
    def generar_reporte_cumplimiento(asignaciones):
        print("\n=================================================")
        print("           REPORTE DE CUMPLIMIENTO DE ACTIVIDADES")
        print("\n=================================================")
        if not asignaciones:
            print(" No hay asignaciones registradas en el sistema.")
            return

        for asig in asignaciones:
            estado_entrega = asig.estado
            nota_str = "Sin Calificar"
            obs_str = "N/A"

            if asig.entrega:
                estado_entrega = f"Entregado el {asig.entrega.fecha_entrega.strftime('%Y-%m-%d %H:%M')}"
                if asig.entrega.calificacion:
                    nota_str = f"{asig.entrega.calificacion.puntuacion} / {asig.actividad.puntaje_maximo}"
                    obs_str = asig.entrega.calificacion.observaciones

            print(f"    Actividad: {asig.actividad.titulo}")
            print(f"    Aprendiz: {asig.aprendiz.nombre} (Ficha: {asig.aprendiz.ficha})")
            print(f"    Fecha Límite: {asig.fecha_limite_entrega}")
            print(f"    Estado: {estado_entrega}")
            print(f"    Nota: {nota_str}")
            print(f"    Observaciones: {obs_str}")
            print("----------------------------------------------")