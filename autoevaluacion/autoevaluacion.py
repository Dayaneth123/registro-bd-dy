import autoevaluacion.acciones as modelo

connection = modelo.Conexion()
dataBase = connection.conectar()
cursor = dataBase.cursor()

class Autoevaluacion:
    
    def __init__(self, idAutoevaluacion=None, nombreAutoevaluacion="", fechaRegistro=None,
                 fechaInicio=None, fechaFin=None, idPrograma_FK=None, idUsuario_FK=None):
        self.idAutoevaluacion = idAutoevaluacion
        self.nombreAutoevaluacion = nombreAutoevaluacion
        self.fechaRegistro = fechaRegistro
        self.fechaInicio = fechaInicio
        self.fechaFin = fechaFin
        self.idPrograma_FK = idPrograma_FK
        self.idUsuario_FK = idUsuario_FK

    def guardar(self):
        sql = """
        INSERT INTO autoevaluaciones(
            idAutoevaluacion,
            nombreAutoevaluacion,
            fechaRegistro,
            fechaInicio,
            fechaFin,
            idPrograma_FK,
            idUsuario_FK
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        autoevaluacion_data = (
            self.idAutoevaluacion,
            self.nombreAutoevaluacion,
            self.fechaRegistro,
            self.fechaInicio,
            self.fechaFin,
            self.idPrograma_FK,
            self.idUsuario_FK
        )

        try:
            cursor.execute(sql, autoevaluacion_data)
            dataBase.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al guardar la autoevaluación:", e)
            dataBase.rollback()

            result = [0, self]

        return result
