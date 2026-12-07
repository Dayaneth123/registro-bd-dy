import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Evidencia:

    def __init__(self, id_evidencia=None, nombre_evidencia="", idCondicion_FK=None,
                 idPrograma_FK=None, ruta_archivo="", tipo_archivo="",
                 idUsuario_FK=None, idCentro_FK=None):

        self.id_evidencia = id_evidencia
        self.nombre_evidencia = nombre_evidencia
        self.idCondicion_FK = idCondicion_FK
        self.idPrograma_FK = idPrograma_FK
        self.ruta_archivo = ruta_archivo
        self.tipo_archivo = tipo_archivo
        self.idUsuario_FK = idUsuario_FK
        self.idCentro_FK = idCentro_FK

    def listar_condiciones(self):
        sql = "SELECT idCondicion, nombre FROM condiciones"
        try:
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error al consultar las condiciones:", e)
            return []

    def listar_programas(self):
        sql = "SELECT idPrograma, nombrePrograma FROM programas_formacion"
        try:
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error al consultar los programas:", e)
            return []

    def mirar_evidencias(self):
        sql = """
        SELECT e.idEvidencia,
               e.nombre_archivo,
               e.tipo_archivo,
               e.fecha_carga,
               p.nombrePrograma,
               c.nombre
        FROM evidencias e
        LEFT JOIN programas_formacion p ON p.idPrograma = e.idPrograma_FK
        LEFT JOIN condiciones c ON c.idCondicion = e.idCondicion_FK
        ORDER BY e.idEvidencia
        """
        try:
            cursor.execute(sql)
            evidencias = cursor.fetchall()
        except Exception as e:
            print("Error al consultar las evidencias:", e)
            return []

        if not evidencias:
            print("\nNo hay evidencias registradas.")
            return []

        print("\n=== EVIDENCIAS REGISTRADAS ===")
        for ev in evidencias:
            print("\n******************************************")
            print(f"ID: {ev[0]}")
            print(f"Evidencia: {ev[1]} ({ev[2] if ev[2] else 'sin tipo'})")
            print(f"Fecha de carga: {ev[3]}")
            print(f"Programa: {ev[4] if ev[4] else 'Sin programa'}")
            print(f"Condición: {ev[5] if ev[5] else 'Sin condición'}")
            print("******************************************")

        return evidencias

    def realizar_evidencia(self):
        sql = """
        INSERT INTO evidencias(
            nombre_archivo,
            ruta_archivo,
            tipo_archivo,
            fecha_carga,
            idCondicion_FK,
            idUsuario_FK,
            idPrograma_FK,
            idCentro_FK
        )
        VALUES (%s, %s, %s, CURDATE(), %s, %s, %s, %s)
        """

        datos = (
            self.nombre_evidencia,
            self.ruta_archivo,
            self.tipo_archivo,
            self.idCondicion_FK,
            self.idUsuario_FK,
            self.idPrograma_FK,
            self.idCentro_FK
        )

        try:
            cursor.execute(sql, datos)
            database.commit()
            return cursor.rowcount >= 1
        except Exception as e:
            print("Error al realizar la evidencia:", e)
            database.rollback()
            return False
