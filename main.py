"""
Proyecto python y mysql por consola 
-Abrir un asistente 
-Login o registro
-Si elegimos , crear un usuario en BBDD
-si elegimos login, indentifica al usuario y nos pregunta 
-Crear nota, mostrar nostas, borrarlas
"""

from registrar import acciones

print("""

=================================================
                INICIO
=================================================

Acciones disponibles:
  - registro
  - login
""")
hazel = acciones.Acciones()

accion = input ("¿Que quiere hacer?:")

if accion == "registro":
    hazel.registro()

    
elif accion == "login":
    hazel.login()

else:
    print("Esa accion no es valida")
