import aseguramientoDG.aseguramientodg as aseguramientodg


class AccionesAseguramientoDG:

    def __init__(self):
        self.programa = aseguramientodg.aseguramentocalidad()

    def crear_programa(self, usuario):
        print(f"\nOK {usuario[2]}!! Vamos a crear un programa de formación...")

        try:
            idPrograma = int(input("ID del programa: "))
            nombrePrograma = input("Nombre del programa: ")
            duracion = input("Duración: ")
            modalidad = input("Modalidad: ")
            fechaRegistro = input("Fecha de registro (AAAA-MM-DD): ")
            fechaActivo = input("Fecha activo en ejecución (AAAA-MM-DD): ")
            idArea_FK = int(input("ID del área: "))
        except ValueError:
            print("\nDato numérico no válido.")
            return

        programa = aseguramientodg.aseguramentocalidad(
            idPrograma, nombrePrograma, duracion, modalidad,
            fechaRegistro, fechaActivo, idArea_FK
        )
        guardar = programa.guardar()

        if guardar[0] >= 1:
            print("\nPrograma de formación creado correctamente.")
        else:
            print("\nNo se pudo crear el programa de formación.")

    def actualizar_programa(self, usuario):
        print(f"\nOK {usuario[2]}!! Vamos a actualizar un programa de formación...")

        try:
            idPrograma = int(input("ID del programa a actualizar: "))
            nombrePrograma = input("Nuevo nombre del programa: ")
            duracion = input("Nueva duración: ")
            modalidad = input("Nueva modalidad: ")
            fechaRegistro = input("Nueva fecha de registro (AAAA-MM-DD): ")
            fechaActivo = input("Nueva fecha activo en ejecución (AAAA-MM-DD): ")
            idArea_FK = int(input("Nuevo ID del área: "))
        except ValueError:
            print("\nDato numérico no válido.")
            return

        programa = aseguramientodg.aseguramentocalidad(
            idPrograma, nombrePrograma, duracion, modalidad,
            fechaRegistro, fechaActivo, idArea_FK
        )
        actualizado = programa.actualizar()

        if actualizado[0] >= 1:
            print("\nPrograma de formación actualizado correctamente.")
        else:
            print("\nNo se encontró el ID o no se pudo actualizar.")

    def mostrar_programas(self, usuario):
        print(f"\nVale {usuario[2]}!! Lista de programas de formación:")

        programas = self.programa.listar()

        if not programas:
            print("\nNo hay programas registrados.")
            return

        for fila in programas:
            print("\n******************************************")
            print(f"ID: {fila[0]} | Programa: {fila[1]}")
            print(f"Duración: {fila[2]} | Modalidad: {fila[3]}")
            print(f"Registro: {fila[4]} | Activo: {fila[5]} | Área ID: {fila[6]}")
            print("******************************************")
