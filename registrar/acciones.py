import registrar.usuario as modelo
import registrocalificado.acciones
import aseguramientoDG as acciones


class Acciones:

    def registro(self):
        print("\nOK!! Vamos a registrarte en el sistema.....")

        nombre = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        email = input("¿Cuál es tu email?: ")
        password = input("Digita tu contraseña: ")

        # Datos adicionales de la base de datos
        estadoUsuario = 1
        idrol_FK = int(input("Digita el ID del rol: "))
        idCentro_FK = int(input("Digita el ID del centro: "))
        idCargo_FK = int(input("Digita el ID del cargo: "))
        idAria_FK = int(input("Digita el ID del aria: "))

        # Crear objeto usuario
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

            # Crear objeto para identificar al usuario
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
        rol_usuario = str(usuario[-1]).strip().lower()

        if rol_usuario in ("aseguramiento de calidad", "aseguramiento de calidad dg"):
            #hazElDG = aseguramientoDG.Accion()
            hazElDG.mostrarAcciones(usuario)
            return

        print("""
        ======================================================
                    REGIONEL DE CALIDAD
        ======================================================
        Acciones disponibles:

        1. Añadir registro calificado
        2. listar registros calificados
        3. Crear autoevaluación
        4. Mostar autoevaluación 
        5. Asignar evaluador
        6. listar evaluadores

        7. Salir
        """)

        accion = input("¿Qué quieres hacer?: ")

        hazElDG = registrocalificado.acciones.Acciones()

        if accion == "1":
            hazElDG.añadir(usuario)
            self.proximasAcciones(usuario)

        elif accion == "2":
            hazElDG.listar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "3":
            hazElDG.crear(usuario)
            self.proximasAcciones(usuario)

        elif accion == "4":
            hazElDG.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "5":
            hazElDG.asignar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "6":
            hazElDG.listar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "7":
            print(f"OK {usuario[2]}, ¡hasta pronto!")
            return

        else:
            print("Esa acción no es válida.")
            self.proximasAcciones(usuario)




    def proximasAcciones(self, usuario):
            hazElDG = registrocalificado.acciones.Acciones()

            
            print("""
            ======================================================
                    ASEGURAMIENTO DE CALIDAD GENERAL 
            ======================================================
            Acciones disponibles:
            
            1. Crear programas de formacion
            2. Actualizar programas de formacion
            3. Listar programas de formacion
            4. Borrar programas de formacion
            5. Crear acciones de aseguramiento de calidad
            6. Salir 
                    
            """)
            
            accion = input("¿Qué quieres hacer?: ")
            
            if accion == "1":
                hazElDG.crear(usuario)
                self.proximasAcciones(usuario)
            
            elif accion == "2":
                hazElDG.actualizar(usuario)
                self.proximasAcciones(usuario)
            
            elif accion == "3":
                hazElDG.listar(usuario)
                self.proximasAcciones(usuario)

            elif accion == "4":
                hazElDG.borrar(usuario)
                self.proximasAcciones(usuario)


            elif accion == "5":
                hazElDG.mostrarAcciones(usuario)
                self.proximasAcciones(usuario)
            
        
            elif accion == "6":
                print(f"OK {usuario[1]}, ¡hasta pronto!")
                return
            
            else:
                print("Esa acción no es válida.")
                self.proximasAcciones(usuario)
