import registro_
calificado.registrocalificado as modelo


class AccionesRegistroCalificado:

    def __init__(self):
        pass

    def agregar(self):
        print("\nAgregando un registro calificado...")
        fecha_expedicion = input("Ingrese la fecha de expedición (YYYY-MM-DD): ")
        fecha_vencimiento = input("Ingrese la fecha de vencimiento (YYYY-MM-DD): ")
        años_vigente = int(input("Ingrese los años de vigencia: "))

        registro = modelo.RegistroCalificado(
            fecha_expedicion,
            fecha_vencimiento,
            años_vigente
        )
        resultado = registro.agregar()
        if resultado[0] > 0:
            print("\n✅ Registro calificado agregado exitosamente.")
        else:
            print("\n❌ Error al agregar el registro calificado.")

    def mostrar(self):
        print("\nMostrando registros calificados...")
        registro = modelo.RegistroCalificado("", "", 0)
        registro.mostrar()

    def eliminar(self):
        print("\nEliminando un registro calificado...")
        registro = modelo.RegistroCalificado("", "", 0)
        registros = registro.listar()
        if not registros:
            print("\n⚠️  No hay registros para eliminar.")
            return

        print("\n========== REGISTROS CALIFICADOS ==========")
        for i, item in enumerate(registros, start=1):
            print(f"{i}. ID: {item[0]} | Exp: {item[1]} | Venc: {item[2]} | Vig: {item[3]} años")

        opcion = int(input("\nElija el número del registro a eliminar: "))
        registro.id_registro = registros[opcion - 1][0]
        resultado = registro.eliminar()
        if resultado[0] > 0:
            print("\n✅ Registro calificado eliminado exitosamente.")
        else:
            print("\n❌ Error al eliminar el registro calificado.")

    def asignar(self):
        print("\nAsignando evaluadores a un registro calificado...")
        registro = modelo.RegistroCalificado("", "", 0)
        registro.asignar()

    def ver_programas(self):
        print("\nMostrando los programas de formación...")
        registro = modelo.RegistroCalificado("", "", 0)
        registro.ver_programas()

    def crear_autoevaluacion(self):
        print("\nCreando una autoevaluación...")
        registro = modelo.RegistroCalificado("", "", 0)
        registro.crear_autoevaluacion()

    def subir_evidencias(self):
        print("\nSubiendo una evidencia...")
        registro = modelo.RegistroCalificado("", "", 0)
        registro.subir_evidencia()