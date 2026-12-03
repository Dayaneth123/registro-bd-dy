import registrocalificado.registrocalificado as modelo

# El usuario llega como la fila completa de la tabla usuarios:
# usuario[0] = idUsuario, usuario[2] = nombreUsuario, usuario[8] = idCentro_FK


class Acciones:

    def añadir(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a añadir un registro calificado....")

        registro = modelo.RegistroCalificado()
        programas = registro.listarProgramas()

        if not programas:
            print("\nNo hay programas registrados.")
            return

        print("\nProgramas disponibles:")
        for numero, programa in enumerate(programas, start=1):
            print(f"  {numero}. {programa[1]}")

        try:
            eleccion = int(input("\nDigita el número del programa: "))
            idPrograma = programas[eleccion - 1][0]
            fechaExpedicion = input("Fecha de expedición (AAAA-MM-DD): ")
            añosVigente = int(input("Años de vigencia: "))
        except (ValueError, IndexError):
            print("\nDato no válido.")
            return

        registro = modelo.RegistroCalificado(
            fechaExpedicion,
            añosVigente,
            idPrograma,
            usuario[8]
        )

        guardar = registro.guardar()

        if guardar[0] >= 1:
            print("\nPerfecto, has guardado el registro calificado.")
        else:
            print(f"\nNo se ha guardado el registro, lo siento {usuario[2]}")

    def mostrar(self, usuario):

        print(f"\nVale {usuario[2]}!! Estos son los registros calificados:")

        registro = modelo.RegistroCalificado()
        registros = registro.listar()

        if not registros:
            print("\nNo hay registros calificados.")
            return

        for numero, fila in enumerate(registros, start=1):
            print("\n******************************************")
            print(f"{numero}. Programa: {fila[6]}")
            print(f"   Expedición: {fila[1]}")
            print(f"   Vencimiento: {fila[2]}")
            print(f"   Estado: {fila[3]}")
            print("******************************************")

    def asignar(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a asignar un evaluador....")

        registro = modelo.RegistroCalificado()

        registros = registro.listar()
        if not registros:
            print("\nNo hay registros calificados.")
            return

        print("\nRegistros calificados:")
        for numero, fila in enumerate(registros, start=1):
            print(f"  {numero}. {fila[6]} (vence {fila[2]})")

        try:
            eleccion = int(input("\nDigita el número del registro: "))
            elegido = registros[eleccion - 1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        evaluadores = registro.listarEvaluadores()
        if not evaluadores:
            print("\nNo hay usuarios con rol Aseguramiento de Calidad.")
            return

        print("\nEvaluadores disponibles:")
        for numero, fila in enumerate(evaluadores, start=1):
            print(f"  {numero}. {fila[1]} {fila[2]}")

        try:
            eleccion = int(input("\nDigita el número del evaluador: "))
            evaluador = evaluadores[eleccion - 1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        asignar = registro.asignar(elegido, evaluador)

        if asignar[0] >= 1:
            print("\nEvaluador asignado correctamente.")
        else:
            print("\nNo se pudo asignar el evaluador.")
