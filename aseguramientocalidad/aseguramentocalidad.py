import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class aseguramentocalidad:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion 

    def guardar(self):
        sql = """
        INSERT INTO aseguramentocalidad(
            nombre,
            descripcion
        )
        VALUES (%s, %s)
        """

        aseguramentocalidad_data = (
            self.nombre,
            self.descripcion
        )

        try:
            cursor.execute(sql, aseguramentocalidad_data)
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al guardar el aseguramiento de calidad:", e)
            database.rollback() 