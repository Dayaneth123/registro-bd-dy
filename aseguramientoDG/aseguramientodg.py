import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class aseguramentocalidad:
    def __init__(self, idPrograma=None, nombrePrograma="", duracion="", modalidad="",
                 fechaRegistro=None, FechActivoEnEjecución=None, idArea_FK=None):
        self.idPrograma = idPrograma
        self.nombrePrograma = nombrePrograma
        self.duracion = duracion
        self.modalidad = modalidad
        self.fechaRegistro = fechaRegistro
        self.FechActivoEnEjecución = FechActivoEnEjecución
        self.idArea_FK = idArea_FK

    def guardar(self):
        sql = """
        INSERT INTO programas_formacion(
            idPrograma,
            nombrePrograma,
            duracion,
            modalidad,
            fechaRegistro,
            FechActivoEnEjecución,
            idArea_FK
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        aseguramentocalidad_data = (
            self.idPrograma,
            self.nombrePrograma,
            self.duracion,
            self.modalidad,
            self.fechaRegistro,
            self.FechActivoEnEjecución,
            self.idArea_FK
        )

        try:
            cursor.execute(sql, aseguramentocalidad_data)
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al guardar el aseguramiento de calidad:", e)
            database.rollback()

            result = [0, self]

        return result

    def actualizar(self):
        sql = """
        UPDATE programas_formacion
        SET nombrePrograma = %s,
            duracion = %s,
            modalidad = %s,
            fechaRegistro = %s,
            FechActivoEnEjecución = %s,
            idArea_FK = %s
        WHERE idPrograma = %s
        """

        datos = (
            self.nombrePrograma,
            self.duracion,
            self.modalidad,
            self.fechaRegistro,
            self.FechActivoEnEjecución,
            self.idArea_FK,
            self.idPrograma
        )

        try:
            cursor.execute(sql, datos)
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al actualizar el programa de formación:", e)
            database.rollback()

            result = [0, self]

        return result

    def listar(self):
        sql = """
        SELECT idPrograma, nombrePrograma, duracion, modalidad,
               fechaRegistro, FechActivoEnEjecución, idArea_FK
        FROM programas_formacion
        """
        cursor.execute(sql)
        return cursor.fetchall()
