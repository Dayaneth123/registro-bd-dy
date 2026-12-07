import datetime
import registrocalificado.registrocalificado as modelo

# usuario[0] = idUsuario, usuario[2] = nombreUsuario, usuario[8] = idCentro_FK


class AccionesRegistroCalificado:

    def __init__(self):
        self.registro = modelo.RegistroCalificado()

    def sumar_anios(self, fecha, anios):
        try:
            return fecha.replace(year=fecha.year + anios)
        except ValueError:
            return fecha.replace(month=2, day=28, year=fecha.year + anios)

    def resumir(self, texto, largo=110):
        texto = " ".join(str(texto).split())
        return texto if len(texto) <= largo else texto[:largo].rstrip() + "..."

    def anadir_registro(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a añadir un registro calificado....")

        registro = self.registro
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
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        fecha_inicio = input("Fecha de expedición (DD/MM/AAAA): ")
        try:
            fecha_inicio = datetime.datetime.strptime(fecha_inicio, "%d/%m/%Y").date()
        except ValueError:
            print("\nLa fecha ingresada no es válida")
            return

        fecha_final = self.sumar_anios(fecha_inicio, 7)
        fecha_de_renovacion = self.sumar_anios(fecha_final, -1)
        fecha_1_autoevaluacion = self.sumar_anios(fecha_inicio, 2)
        fecha_2_autoevaluacion = self.sumar_anios(fecha_inicio, 5)

        registro = modelo.RegistroCalificado(
            fecha_inicio,
            7,
            idPrograma,
            usuario[8]
        )

        guardar = registro.guardar()

        if guardar[0] >= 1:
            print("\nPerfecto, has guardado el registro calificado.")
            print(f"  Fecha de expedición:        {fecha_inicio.strftime('%d/%m/%Y')}")
            print(f"  Fecha de vencimiento:       {fecha_final.strftime('%d/%m/%Y')}")
            print(f"  Fecha de renovación:        {fecha_de_renovacion.strftime('%d/%m/%Y')}")
            print(f"  1ra Autoevaluación (2 años): {fecha_1_autoevaluacion.strftime('%d/%m/%Y')}")
            print(f"  2da Autoevaluación (5 años): {fecha_2_autoevaluacion.strftime('%d/%m/%Y')}")
        else:
            print(f"\nNo se ha guardado el registro, lo siento {usuario[2]}")

    def mostrar_registros(self, usuario):

        print(f"\nVale {usuario[2]}!! Estos son los registros calificados:")

        registro = self.registro
        registros = registro.listar()

        if not registros:
            print("\nNo hay registros calificados.")
            return

        for numero, fila in enumerate(registros, start=1):
            fecha_inicio = fila[1]
            fecha_final = fila[2]
            fecha_de_renovacion = self.sumar_anios(fecha_final, -1)
            fecha_1_autoevaluacion = self.sumar_anios(fecha_inicio, 2)
            fecha_2_autoevaluacion = self.sumar_anios(fecha_inicio, 5)

            print("\n******************************************")
            print(f"{numero}. Programa: {fila[6]}")
            print(f"   Expedición:         {fecha_inicio.strftime('%d/%m/%Y')}")
            print(f"   Vencimiento:        {fecha_final.strftime('%d/%m/%Y')}")
            print(f"   Renovación:         {fecha_de_renovacion.strftime('%d/%m/%Y')}")
            print(f"   1ra Autoevaluación: {fecha_1_autoevaluacion.strftime('%d/%m/%Y')}")
            print(f"   2da Autoevaluación: {fecha_2_autoevaluacion.strftime('%d/%m/%Y')}")
            print(f"   Estado:             {fila[3]}")
            print("******************************************")

    def subir_evidencias(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a subir una evidencia....")

        registro = self.registro
        programas = registro.listarProgramas()
        condiciones = registro.listarCondiciones()

        if not programas or not condiciones:
            print("\nFaltan programas o condiciones registradas.")
            return

        print("\nProgramas disponibles:")
        for numero, p in enumerate(programas, start=1):
            print(f"  {numero}. {p[1]}")

        try:
            eleccion_p = int(input("\nDigita el número del programa: "))
            idPrograma = programas[eleccion_p - 1][0]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        print("\nCondiciones disponibles:")
        for numero, c in enumerate(condiciones, start=1):
            print(f"  {numero}. {c[1]}")

        try:
            eleccion_c = int(input("\nDigita el número de la condición: "))
            idCondicion = condiciones[eleccion_c - 1][0]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        nombre_archivo = input("Nombre del archivo: ")
        ruta_archivo = input("Ruta del archivo: ")
        tipo_archivo = input("Tipo de archivo (pdf, docx, xlsx, imagen): ")

        subir = registro.subirEvidencia(
            nombre_archivo,
            ruta_archivo,
            tipo_archivo,
            idCondicion,
            usuario[0],
            idPrograma,
            usuario[8]
        )

        if subir[0] >= 1:
            print("\nEvidencia subida correctamente.")
        else:
            print("\nNo se pudo subir la evidencia.")

    def crear_autoevaluacion(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a crear una autoevaluación....")

        registro = self.registro
        programas = registro.listarProgramas()
        condiciones = registro.listarCondiciones()

        if not programas or not condiciones:
            print("\nDebes tener programas y condiciones registradas primero.")
            return

        # 1. Programa
        print("\nProgramas disponibles:")
        for numero, p in enumerate(programas, start=1):
            print(f"  {numero}. {p[1]}")

        try:
            eleccion_p = int(input("\nDigita el número del programa: "))
            if eleccion_p < 1:
                raise IndexError
            idPrograma = programas[eleccion_p - 1][0]
            nombrePrograma = programas[eleccion_p - 1][1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        # 2. Condición
        print("\nCondiciones disponibles:")
        for numero, c in enumerate(condiciones, start=1):
            print(f"  {numero}. {c[1]}")

        try:
            eleccion_c = int(input("\nDigita el número de la condición: "))
            if eleccion_c < 1:
                raise IndexError
            idCondicion = condiciones[eleccion_c - 1][0]
            nombreCondicion = condiciones[eleccion_c - 1][1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        # 3. Ítems de la condición elegida
        items = registro.listarItems(idCondicion)
        if not items:
            print("\nEsa condición no tiene ítems registrados.")
            return

        print(f"\nÍtems de la condición \"{nombreCondicion}\":")
        for numero, it in enumerate(items, start=1):
            print(f"  {numero}. {self.resumir(it[1])}")

        try:
            eleccion_i = int(input("\nDigita el número del ítem que se va a evaluar: "))
            if eleccion_i < 1:
                raise IndexError
            idItem = items[eleccion_i - 1][0]
            textoItem = items[eleccion_i - 1][1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        # 4. Usuario que va a evaluar ese ítem
        usuarios = registro.listarUsuarios()
        if not usuarios:
            print("\nNo hay usuarios activos para asignar.")
            return

        print("\nUsuarios disponibles:")
        for numero, u in enumerate(usuarios, start=1):
            print(f"  {numero}. {u[1]} {u[2]} ({u[3]})")

        try:
            eleccion_u = int(input("\nDigita el número del usuario que va a evaluar: "))
            if eleccion_u < 1:
                raise IndexError
            evaluador = usuarios[eleccion_u - 1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        # 5. Registro calificado del programa elegido (si tiene)
        idRegistro = None
        registros = [r for r in registro.listar() if r[4] == idPrograma]
        if len(registros) == 1:
            idRegistro = registros[0][0]
        elif len(registros) > 1:
            print("\nRegistros calificados de este programa:")
            for numero, r in enumerate(registros, start=1):
                print(f"  {numero}. Registro #{r[0]} (vence {r[2].strftime('%d/%m/%Y')})")
            try:
                eleccion_r = int(input("\nDigita el número del registro calificado: "))
                if eleccion_r < 1:
                    raise IndexError
                idRegistro = registros[eleccion_r - 1][0]
            except (ValueError, IndexError):
                print("\nOpción no válida.")
                return

        crear = registro.crearAutoevaluacion(
            idCondicion,
            idPrograma,
            idItem,
            evaluador[0],
            idRegistro
        )

        if crear[0] >= 1:
            print("\nAutoevaluación creada correctamente.")
            print("\n******************************************")
            print(f"Usuario que evalúa: {evaluador[1]} {evaluador[2]}")
            print(f"Programa:           {nombrePrograma}")
            print(f"Condición:          {nombreCondicion}")
            print(f"Ítem:               {self.resumir(textoItem, 200)}")
            print("******************************************")
        else:
            print("\nNo se pudo crear la autoevaluación.")

    def actualizar_autoevaluacion(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a actualizar una autoevaluación....")

        registro = self.registro
        lista = registro.listarAutoevaluaciones()

        if not lista:
            print("\nNo hay autoevaluaciones registradas.")
            return

        for numero, fila in enumerate(lista, start=1):
            print(f"  {numero}. ID {fila[0]} | {fila[1]} | Condición: {fila[2]} | Total: {fila[7]}")

        try:
            eleccion = int(input("\nDigita el número de la autoevaluación a actualizar: "))
            elegida = lista[eleccion - 1]
            nota1 = float(input("Nueva Nota 1: "))
            n2 = input("Nueva Nota 2 (Enter si no aplica): ").strip()
            nota2 = float(n2) if n2 else None
            n3 = input("Nueva Nota 3 (Enter si no aplica): ").strip()
            nota3 = float(n3) if n3 else None
        except (ValueError, IndexError):
            print("\nDato no válido.")
            return

        act = registro.actualizarAutoevaluacion(elegida[0], nota1, nota2, nota3)

        if act[0] >= 1:
            print("\nAutoevaluación actualizada correctamente.")
        else:
            print("\nNo se pudo actualizar la autoevaluación.")

    def ver_resultados(self, usuario):

        print(f"\nVale {usuario[2]}!! Resultados de autoevaluación:")

        registro = self.registro
        lista = registro.listarAutoevaluaciones()

        if not lista:
            print("\nNo hay resultados de autoevaluación.")
            return

        for fila in lista:
            print("\n******************************************")
            print(f"ID Autoevaluación: {fila[0]}")
            print(f"Usuario que evalúa: {fila[11] if fila[11] else 'Sin asignar'}")
            print(f"Programa: {fila[1]}")
            print(f"Condición: {fila[2]}")
            print(f"Ítem: {self.resumir(fila[10], 200) if fila[10] else 'Sin ítem'}")
            print(f"Evidencia: {fila[3] if fila[3] else 'Sin evidencia'}")
            print(f"Notas: N1={fila[4]} | N2={fila[5]} | N3={fila[6]}")
            print(f"Valor Total: {fila[7]}")
            print("******************************************")

    def eliminar_autoevaluacion(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a eliminar un programa de autoevaluación....")

        registro = self.registro
        lista = registro.listarAutoevaluaciones()

        if not lista:
            print("\nNo hay autoevaluaciones registradas.")
            return

        for numero, fila in enumerate(lista, start=1):
            print(f"  {numero}. ID {fila[0]} | {fila[1]} | Condición: {fila[2]} | Total: {fila[7]}")

        try:
            eleccion = int(input("\nDigita el número a eliminar: "))
            elegida = lista[eleccion - 1]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        elim = registro.eliminarAutoevaluacion(elegida[0])

        if elim[0] >= 1:
            print("\nPrograma de autoevaluación eliminado correctamente.")
        else:
            print("\nNo se pudo eliminar.")

    def asignar_evaluador(self, usuario):

        print(f"\nOK {usuario[2]}!! Vamos a asignar un evaluador....")

        registro = self.registro

        registros = registro.listar()
        if not registros:
            print("\nNo hay registros calificados.")
            return

        print("\nRegistros calificados:")
        for numero, fila in enumerate(registros, start=1):
            print(f"  {numero}. {fila[6]} (vence {fila[2].strftime('%d/%m/%Y')})")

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
