import registrar.usuario as modelo
#import evaluadores.acciones 
import registrocalificado.acciones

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
                    f"\nBienvenido {login[1]}, "
                    f"has ingresado correctamente "
                    f"el {login[6]}"
                )

                self.proximasAcciones(login)

            else:
                print("\nLogin incorrecto!! Verifica tus datos.")

        except Exception as e:
            print(f"Error al iniciar sesión: {e}")

    def proximasAcciones(self, usuario):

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
        7. Ver programa de autoevaluacion
        8. Ver resultado de la autoevaluacion
        9. Eliminar programa de autoevaluacion
        10. Salir 
        
        """)

        accion = input("¿Qué quieres hacer?: ")

        hazEl = registrocalificado.acciones.Acciones()

        if accion == "1":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "2":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "3":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "4":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "5":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "6":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "7":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "8":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)        

        elif accion == "9":
            hazEl.borrar(usuario)
            self.proximasAcciones(usuario)

        elif accion == "10":
            print(f"OK {usuario[1]}, ¡hasta pronto!")
            return

        else:
            print("Esa acción no es válida.")
            self.proximasAcciones(usuario)




    def proximasAcciones(self, usuario):
            
            print("""
            ======================================================
                        MENU DE REGISTRO
            ======================================================
            Acciones disponibles:
            
            1. Crear programas de formacion
            2. Actualisar programas de formacion
            3. listas programas de formacion
            4. Salir 
                    
            """)
            
            accion = input("¿Qué quieres hacer?: ")
            
            hazEl = registrocalificado.acciones.Acciones()
            
            if accion == "1":
                hazEl.mostrar(usuario)
                self.proximasAcciones(usuario)
            
            elif accion == "2":
                hazEl.mostrar(usuario)
                self.proximasAcciones(usuario)
            
            elif accion == "3":
                hazEl.mostrar(usuario)
                self.proximasAcciones(usuario)
            
        
            elif accion == "4":
                print(f"OK {usuario[1]}, ¡hasta pronto!")
                return
            
            else:
                print("Esa acción no es válida.")
                self.proximasAcciones(usuario)