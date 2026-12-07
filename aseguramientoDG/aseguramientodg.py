import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class aseguramentocalidad:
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
        INSERT INTO aseguramentocalidad(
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
