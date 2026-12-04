import aseguramientocalidad.acciones as acciones
import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Accion:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion

    def guardar(self):
        sql = """
        INSERT INTO acciones(nombre, descripcion)
        VALUES (%s, %s)
        """

        accion_data = (
            self.nombre,
            self.descripcion
        )

    def mostrar(self, usuario):
        sql = """
        SELECT idAccion, nombre, descripcion
        FROM acciones
        """

    def mostrarAcciones(self, usuario):
        print("""
        ======================================================
                    ACCIONES DE ASEGURAMIENTO DE CALIDAD
        ======================================================
        
        1. Mostrar acciones
        2. Crear acción
        3. Actualizar acción
        4. Borrar acción
        5. Salir
        """)

    def borrar(self, usuario):
        sql = """
        DELETE FROM acciones
        WHERE idAccion = %s
        """
        delete_id = input("Ingrese el ID de la acción que desea eliminar: ")     

        try:
            cursor.execute(sql, (delete_id,))
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al guardar la acción:", e)
            database.rollback() 

            result = [0, self]

        return result

    