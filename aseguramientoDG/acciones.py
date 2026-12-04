import aseguramientoDG.aseguramientodg as aseguramientodg
import registrar.conexion as conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Accion:
    def __init__(self, idPrograma, nombrePrograma, duracion, modalidad, fechaRegistro, FechActivoEnEjecución, idArea_FK):
        self.idPrograma = idPrograma
        self.nombrePrograma = nombrePrograma
        self.duracion = duracion
        self.modalidad = modalidad
        self.fechaRegistro = fechaRegistro
        self.FechActivoEnEjecución = FechActivoEnEjecución
        self.idArea_FK = idArea_FK

    def guardar(self):
        sql = """
        INSERT INTO acciones(idPrograma, nombrePrograma, duracion, modalidad, fechaRegistro, FechActivoEnEjecución, idArea_FK)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        accion_data = (
            self.idPrograma,
            self.nombrePrograma,
            self.duracion,
            self.modalidad,
            self.fechaRegistro,
            self.FechActivoEnEjecución,
            self.idArea_FK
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

    
