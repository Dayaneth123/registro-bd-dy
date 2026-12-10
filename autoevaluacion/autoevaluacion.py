from registrar import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Autoevaluacion:

    def __init__(self, id_registro=None, id_programa=None, id_condicion=None,
                 id_item=None, id_usuario=None, id_evidencia=None):
        self.id_registro = id_registro
        self.id_programa = id_programa
        self.id_condicion = id_condicion
        self.id_item = id_item
        self.id_usuario = id_usuario
        self.id_evidencia = id_evidencia

    def listar_registros(self):
        sql = """
        SELECT rc.idRegistro,
               p.nombrePrograma,
               rc.autoevaluacionInicio,
               rc.autoevaluacionFinal,
               rc.idPrograma_FK
        FROM registro_calificado rc
        INNER JOIN programas_formacion p ON p.idPrograma = rc.idPrograma_FK
        WHERE rc.estado = 'activo'
        ORDER BY p.nombrePrograma
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def listar_condiciones(self):
        sql = "SELECT idCondicion, nombre FROM condiciones ORDER BY idCondicion"
        cursor.execute(sql)
        return cursor.fetchall()

    def listar_items(self):
        sql = """
        SELECT idItem, item
        FROM items
        WHERE idCondicion_FK = %s
        ORDER BY idItem
        """
        cursor.execute(sql, (self.id_condicion,))
        return cursor.fetchall()

    def listar_evidencias(self):
        sql = """
        SELECT idEvidencia, nombre_archivo, tipo_archivo, fecha_carga
        FROM evidencias
        WHERE idPrograma_FK = %s
        AND idCondicion_FK = %s
        ORDER BY idEvidencia
        """
        cursor.execute(sql, (self.id_programa, self.id_condicion))
        return cursor.fetchall()

    def listar_usuarios(self):
        sql = """
        SELECT idUsuario, nombreUsuario, apellidoUsuario, correoUsuario
        FROM usuarios
        WHERE estadoUsuario = 1
        ORDER BY nombreUsuario
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def crear(self):
        sql = """
        INSERT INTO autoevaluacion(
            idRegistro_FK,
            idPrograma_FK,
            idCondicion_FK,
            idItem_FK,
            idEvidencia_FK,
            idusuario_FK1
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        datos = (
            self.id_registro,
            self.id_programa,
            self.id_condicion,
            self.id_item,
            self.id_evidencia,
            self.id_usuario
        )

        try:
            cursor.execute(sql, datos)
            database.commit()
            resultado = [cursor.rowcount, self]
        except Exception as e:
            print("Error al crear la autoevaluación:", e)
            database.rollback()
            resultado = [0, self]

        return resultado

    def mostrar(self):
        sql = """
        SELECT a.idAutoevaluacion,
               CONCAT(u.nombreUsuario, ' ', u.apellidoUsuario),
               p.nombrePrograma,
               c.nombre,
               i.item,
               e.nombre_archivo,
               a.nota1,
               a.nota2,
               a.nota3,
               a.valortotal
        FROM autoevaluacion a
        INNER JOIN programas_formacion p ON p.idPrograma = a.idPrograma_FK
        INNER JOIN condiciones c ON c.idCondicion = a.idCondicion_FK
        LEFT JOIN items i ON i.idItem = a.idItem_FK
        LEFT JOIN usuarios u ON u.idUsuario = a.idusuario_FK1
        LEFT JOIN evidencias e ON e.idEvidencia = a.idEvidencia_FK
        ORDER BY a.idAutoevaluacion
        """
        cursor.execute(sql)
        return cursor.fetchall()
