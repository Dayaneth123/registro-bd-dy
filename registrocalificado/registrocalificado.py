import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class RegistroCalificado:

    def __init__(self, fechaExpedicion="", añosVigente=0,
                 idPrograma_FK=None, idCentro_FK=None):

        self.fechaExpedicion = fechaExpedicion
        self.añosVigente = añosVigente
        self.idPrograma_FK = idPrograma_FK
        self.idCentro_FK = idCentro_FK

    def guardar(self):

        # La tabla registro_calificado no tiene autoincremento,
        # por eso se calcula el siguiente idRegistro.
        sql = """
        INSERT INTO registro_calificado(
            idRegistro,
            fechaExpedicion,
            fechaVencimento,
            `añosVigente`,
            estado,
            idPrograma_FK,
            idCentro_FK
        )
        SELECT IFNULL(MAX(idRegistro), 0) + 1,
               %s,
               DATE_ADD(%s, INTERVAL %s YEAR),
               %s,
               'activo',
               %s,
               %s
        FROM registro_calificado
        """

        registro = (
            self.fechaExpedicion,
            self.fechaExpedicion,
            self.añosVigente,
            self.añosVigente,
            self.idPrograma_FK,
            self.idCentro_FK
        )

        try:
            cursor.execute(sql, registro)
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al guardar el registro calificado:", e)
            database.rollback()

            result = [0, self]

        return result

    def listar(self):

        sql = """
        SELECT rc.idRegistro,
               rc.fechaExpedicion,
               rc.fechaVencimento,
               rc.estado,
               rc.idPrograma_FK,
               rc.idCentro_FK,
               p.nombrePrograma
        FROM registro_calificado rc
        INNER JOIN programas_formacion p
            ON p.idPrograma = rc.idPrograma_FK
        """

        cursor.execute(sql)
        result = cursor.fetchall()

        return result

    def listarProgramas(self):

        sql = "SELECT idPrograma, nombrePrograma FROM programas_formacion"

        cursor.execute(sql)
        result = cursor.fetchall()

        return result

    def listarEvaluadores(self):

        sql = """
        SELECT u.idUsuario,
               u.nombreUsuario,
               u.apellidoUsuario,
               u.idrol_FK
        FROM usuarios u
        INNER JOIN roles r
            ON r.idRol = u.idrol_FK
        WHERE r.nombrerol = 'Aseguramiento de Calidad'
        AND u.estadoUsuario = 1
        """

        cursor.execute(sql)
        result = cursor.fetchall()

        return result

    def asignar(self, registro, evaluador):

        # registro  = fila de listar()
        # evaluador = fila de listarEvaluadores()
        sql = """
        INSERT INTO aseguramiento_calidad(
            nombreAseguramiento,
            idUsuario_FK,
            idRol_FK,
            idCentro_Fk,
            idPrograma_FK,
            fechaInicio,
            fechaFinal
        )
        VALUES (%s, %s, %s, %s, %s, CURDATE(), %s)
        """

        asignacion = (
            f"Registro {registro[0]}",
            evaluador[0],
            evaluador[3],
            registro[5],
            registro[4],
            registro[2]
        )

        try:
            cursor.execute(sql, asignacion)
            database.commit()

            result = [cursor.rowcount, self]

        except Exception as e:
            print("Error al asignar el evaluador:", e)
            database.rollback()

            result = [0, self]

        return result
