import evaluadores.evidencia as evidencia
import evaluadores.evaluador as evaluador


class AccionesEvaluador:

    def __init__(self):
        self.evidencia = evidencia.Evidencia(None, "", None)

    def mirar_evidencias(self, usuario=None):
        print("Mostrando las evidencias...")
        registro = evidencia.Evidencia(
            id_evidencia=None,
            nombre_evidencia="",
            idCondicion_FK=None,
        )
        registro.mirar_evidencias()

    def realizar_evidencia(self, usuario):
        # usuario[0] = idUsuario | usuario[8] = idCentro_FK
        print("Realizando una evidencia...")

        condiciones = self.evidencia.listar_condiciones()
        if not condiciones:
            print("No hay condiciones registradas.")
            return

        programas = self.evidencia.listar_programas()
        if not programas:
            print("No hay programas registrados.")
            return

        print("\nPROGRAMAS")
        for i, programa in enumerate(programas, start=1):
            print(f"{i}. {programa[1]}")
        try:
            opcion_p = int(input("Elija el programa por su número: "))
        except ValueError:
            print("Debe ingresar un número.")
            return
        if opcion_p < 1 or opcion_p > len(programas):
            print("Opción no válida.")
            return

        print("\nCONDICIONES")
        for i, condicion in enumerate(condiciones, start=1):
            print(f"{i}. {condicion[1]}")
        try:
            opcion = int(input("Elija la condición por su número: "))
        except ValueError:
            print("Debe ingresar un número.")
            return
        if opcion < 1 or opcion > len(condiciones):
            print("Opción no válida.")
            return

        nombre = input("Ingrese el nombre de la evidencia: ").strip()
        ruta = input("Ingrese la ruta del archivo: ").strip()
        tipo = input("Tipo de archivo (pdf, docx, xlsx, imagen): ").strip()

        if not nombre or not ruta:
            print("El nombre y la ruta de la evidencia son obligatorios.")
            return

        self.evidencia = evidencia.Evidencia(
            id_evidencia=None,
            nombre_evidencia=nombre,
            idCondicion_FK=condiciones[opcion - 1][0],
            idPrograma_FK=programas[opcion_p - 1][0],
            ruta_archivo=ruta,
            tipo_archivo=tipo,
            idUsuario_FK=usuario[0],
            idCentro_FK=usuario[8]
        )
        if self.evidencia.realizar_evidencia():
            print("Evidencia realizada exitosamente.")
        else:
            print("Error al realizar la evidencia.")

    def mostrar_resultado(self, usuario):
        print("Mostrando el resultado...")
        resultados = evaluador.AccionesEvaluador()
        resultados.verAutoevaluaciones(usuario)
        resultados.mostrarResultado(usuario)
