from registrar import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Autoevaluacion:

    def __init__(self, idCondicion_FK, idPrograma_FK, idItem_FK,
                 idusuario_FK1, idRegistro_FK=None):

        self.idAutoevaluacion = None
        self.idCondicion_FK = idCondicion_FK
        self.idPrograma_FK = idPrograma_FK
        self.idItem_FK = idItem_FK
        self.idusuario_FK1 = idusuario_FK1
        self.idRegistro_FK = idRegistro_FK

    def registrar(self):

        sql = """
        INSERT INTO autoevaluacion(
            idCondicion_FK,
            idPrograma_FK,
            idItem_FK,
            idusuario_FK1,
            idRegistro_FK
        )
        VALUES (%s, %s, %s, %s, %s)
        """

        datos = (
            self.idCondicion_FK,
            self.idPrograma_FK,
            self.idItem_FK,
            self.idusuario_FK1,
            self.idRegistro_FK
        )

        try:
            cursor.execute(sql, datos)
            database.commit()
            self.idAutoevaluacion = cursor.lastrowid
            result = [cursor.rowcount, self]
        except Exception as e:
            print("Error al registrar la autoevaluación:", e)
            database.rollback()
            result = [0, self]

        return result
