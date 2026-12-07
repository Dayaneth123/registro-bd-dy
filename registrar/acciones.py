import registrar.usuario as modelo
import evaluadores.acciones as accionesEvaluador
import registrocalificado.acciones
import autoevaluacion.acciones as accionesAutoevaluacion
import aseguramientoDG.acciones as accionesDG


class Acciones:

    def registro(self):
        print("\nOK!! Vamos a registrarte en el sistema.....")

        nombre = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        email = input("¿Cuál es tu email?: ")
        password = input("Digita tu contraseña: ")

        estadoUsuario = 1
        try:
            idrol_FK = int(input("Digita el ID del rol: "))
            idCentro_FK = int(input("Digita el ID del centro: "))
            idCargo_FK = int(input("Digita el ID del cargo: "))
            idAria_FK = int(input("Digita el ID del aria: "))
        except ValueError:
            print("\nLos ID deben ser números. No te has registrado.")
            return

        usuario = modelo.Usuario(
            nombre,
            apellidos,
            email,
            password,
            estadoUsuario,
            idrol_FK,
            idCentro_FK,
            idCargo_FK,
            idAria_FK
        )

        registro = usuario.registrar()

        if registro[0] >= 1:
            print(
                f"\n¡Perfecto {registro[1].nombreUsuario}!"
                f" Te has registrado con el email "
                f"{registro[1].correoUsuario}"
            )
        else:
            print("\n¡No te has registrado correctamente!")

    def login(self):

        print("\nVale!! Identifícate en el sistema...")

        try:
            email = input("¿Cuál es tu email?: ")
            password = input("Digita tu contraseña: ")

            usuario = modelo.Usuario(
                '',
                '',
                email, password, None, None, None, None, None
            )

            login = usuario.identificar()

            if login:
                print(
                    f"\nBienvenido {login[2]}, "
                    f"has ingresado correctamente "
                    f"el {login[1]}"
                )
                self.proximasAcciones(login)
            else:
                print("\nLogin incorrecto!! Verifica tus datos.")

        except Exception as e:
            print(f"Error al iniciar sesión: {e}")

    def proximasAcciones(self, usuario):
        # usuario[9] = idCargo_FK | usuario[-1] = nombreCargo
        id_cargo = usuario[9] if len(usuario) > 9 else None
        nombre_cargo = str(usuario[-1]).strip().lower() if usuario[-1] is not None else ""

        if id_cargo == 6 or nombre_cargo == "evaluador":
            self.proximasAccionesEvaluador(usuario)
            return

        if id_cargo == 5 or "aseguramiento de calidad dg" in nombre_cargo:
            self.proximasAccionesDG(usuario)
            return

        # Solo Aseguramiento de Calidad entra a este menú: por rol (usuario[-2])
        # o por cargo (id 3 "ASEGURAMETO")
        nombre_rol = str(usuario[-2]).strip().lower() if usuario[-2] is not None else ""
        es_aseguramiento = (
            nombre_rol == "aseguramiento de calidad"
            or id_cargo == 3
            or nombre_cargo.startswith("asegura")
        )
        if not es_aseguramiento:
            print("\nAcceso denegado: este menú es exclusivo para Aseguramiento de Calidad.")
            return

        print("""
        ======================================================
                    MENU DE REGISTRO
        ======================================================
        Acciones disponibles:

        1. Añadir registro calificado
        2. Crear autoevaluacion
        3. Subir evidencias 
        4. Actualizar autoevaluacion
        5. Asignar evaluador
        6. Ver resultado de la autoevaluacion
        7. Eliminar programa de autoevaluacion
        8. Salir 
        
        """)

        accion = input("¿Qué quieres hacer?: ")
        hazEl = registrocalificado.acciones.AccionesRegistroCalificado()

        if accion == "1":
            hazEl.anadir_registro(usuario)
            self.proximasAcciones(usuario)
        elif accion == "2":
            accionesAutoevaluacion.AccionesAutoevaluacion().crear()
            self.proximasAcciones(usuario)
        elif accion == "3":
            hazEl.subir_evidencias(usuario)
            self.proximasAcciones(usuario)
        elif accion == "4":
            hazEl.actualizar_autoevaluacion(usuario)
            self.proximasAcciones(usuario)
        elif accion == "5":
            hazEl.asignar_evaluador(usuario)
            self.proximasAcciones(usuario)
        elif accion == "6":
            accionesAutoevaluacion.AccionesAutoevaluacion().mostrar()
            self.proximasAcciones(usuario)
        elif accion == "7":
            hazEl.eliminar_autoevaluacion(usuario)
            self.proximasAcciones(usuario)
        elif accion == "8":
            print(f"OK {usuario[2]}, ¡hasta pronto!")
            return
        else:
            print("Esa acción no es válida.")
            self.proximasAcciones(usuario)

    def proximasAccionesDG(self, usuario):
        id_cargo = usuario[9] if len(usuario) > 9 else None
        nombre_cargo = str(usuario[-1]).strip().lower() if usuario[-1] is not None else ""

        if id_cargo != 5 and "aseguramiento de calidad dg" not in nombre_cargo:
            print("\nAcceso denegado: este menú es exclusivo para Aseguramiento DG.")
            return

        hazEl = accionesDG.AccionesAseguramientoDG()

        print("""
        ======================================================
                MENU ASEGURAMIENTO DE CALIDAD DG
        ======================================================
        Acciones disponibles:

        1. Crear programas de formacion
        2. Actualisar programas de formacion
        3. listas programas de formacion
        4. Salir
        """)

        accion = input("¿Qué quieres hacer?: ")

        if accion == "1":
            hazEl.crear_programa(usuario)
            self.proximasAccionesDG(usuario)
        elif accion == "2":
            hazEl.actualizar_programa(usuario)
            self.proximasAccionesDG(usuario)
        elif accion == "3":
            hazEl.mostrar_programas(usuario)
            self.proximasAccionesDG(usuario)
        elif accion == "4":
            print(f"OK {usuario[2]}, ¡hasta pronto!")
            return
        else:
            print("Esa acción no es válida.")
            self.proximasAccionesDG(usuario)

    def proximasAccionesEvaluador(self, usuario):
        id_cargo = usuario[9] if len(usuario) > 9 else None
        nombre_cargo = str(usuario[-1]).strip().lower() if usuario[-1] is not None else ""

        if id_cargo != 6 and nombre_cargo != "evaluador":
            print("\nAcceso denegado: este menú es exclusivo para usuarios con cargo Evaluador.")
            return

        hazEl = accionesEvaluador.AccionesEvaluador()

        print("""
        ======================================================
                    MENU DE EVALUADOR
        ======================================================
        Acciones disponibles:

            1 ver mis autoevaluaciones 
            2 subir evidencia 
            3 mostrar resultado 
            4 salir
        """)

        accion = input("¿Qué quieres hacer?: ")

        if accion == "1":
            hazEl.ver_mis_autoevaluaciones(usuario)
            self.proximasAccionesEvaluador(usuario)
        elif accion == "2":
            hazEl.realizar_evidencia(usuario)
            self.proximasAccionesEvaluador(usuario)
        elif accion == "3":
            hazEl.mostrar_resultado(usuario)
            self.proximasAccionesEvaluador(usuario)
        elif accion == "4":
            print(f"OK {usuario[2]}, ¡hasta pronto!")
            return
        else:
            print("Esa acción no es válida.")
            self.proximasAccionesEvaluador(usuario)
