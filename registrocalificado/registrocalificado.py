import datetime
import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class RegistroCalificado:

    def __init__(self, fechaExpedicion=None, añosVigente=7,
                 idPrograma_FK=None, idCentro_FK=None):

        self.fechaExpedicion = fechaExpedicion
        self.añosVigente = añosVigente
        self.idPrograma_FK = idPrograma_FK
        self.idCentro_FK = idCentro_FK

    def sumar_anios(self, fecha, anios):
        try:
            return fecha.replace(year=fecha.year + anios)
        except ValueError:
            # Manejo de 29 de febrero en años no bisiestos
            return fecha.replace(month=2, day=28, year=fecha.year + anios)

    def guardar(self):

        fecha_final = self.sumar_anios(self.fechaExpedicion, self.añosVigente)

        sql = """
        INSERT INTO registro_calificado(
            idRegistro,
            fechaExpedicion,
            fechaVencimento,
            fechaRenovacion,
            autoevaluacionInicio,
            autoevaluacionFinal,
            estado,
            idPrograma_FK,
            idCentro_FK
        )
        SELECT IFNULL(MAX(idRegistro), 0) + 1,
               %s,
               %s,
               %s,
               %s,
               %s,
               'activo',
               %s,
               %s
        FROM registro_calificado
        """

        registro = (
            self.fechaExpedicion,
            fecha_final,
            self.sumar_anios(fecha_final, -1),
            self.sumar_anios(self.fechaExpedicion, 2),
            self.sumar_anios(self.fechaExpedicion, 5),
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
        return cursor.fetchall()

    def listarProgramas(self):

        sql = "SELECT idPrograma, nombrePrograma FROM programas_formacion"
        cursor.execute(sql)
        return cursor.fetchall()

    def listarCondiciones(self):

        sql = "SELECT idCondicion, nombre FROM condiciones"
        cursor.execute(sql)
        return cursor.fetchall()

    def listarEvidencias(self):

        sql = "SELECT idEvidencia, nombre_archivo, idCondicion_FK, idPrograma_FK FROM evidencias"
        cursor.execute(sql)
        return cursor.fetchall()

    def listarEvaluadores(self):

        sql = """
        SELECT u.idUsuario,
               u.nombreUsuario,
               u.apellidoUsuario,
               u.idrol_FK
        FROM usuarios u
        INNER JOIN roles r
            ON r.idRol = u.idrol_FK
        WHERE r.nombrerol IN ('Aseguramiento de Calidad', 'Aseguramiento de Calidad DG')
        AND u.estadoUsuario = 1
        """

        cursor.execute(sql)
        return cursor.fetchall()

    def asignar(self, registro, evaluador):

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

    def subirEvidencia(self, nombre_archivo, ruta_archivo, tipo_archivo,
                       idCondicion_FK, idUsuario_FK, idPrograma_FK, idCentro_FK):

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
            nombre_archivo,
            ruta_archivo,
            tipo_archivo,
            idCondicion_FK,
            idUsuario_FK,
            idPrograma_FK,
            idCentro_FK
        )

        try:
            cursor.execute(sql, datos)
            database.commit()
            return [cursor.rowcount, self]
        except Exception as e:
            print("Error al subir la evidencia:", e)
            database.rollback()
            return [0, self]

    def listarItems(self, idCondicion):

        sql = """
        SELECT idItem, item
        FROM items
        WHERE idCondicion_FK = %s
        ORDER BY idItem
        """

        cursor.execute(sql, (idCondicion,))
        return cursor.fetchall()

    def listarUsuarios(self):

        sql = """
        SELECT idUsuario, nombreUsuario, apellidoUsuario, correoUsuario
        FROM usuarios
        WHERE estadoUsuario = 1
        ORDER BY nombreUsuario
        """

        cursor.execute(sql)
        return cursor.fetchall()

    def crearAutoevaluacion(self, idCondicion_FK, idPrograma_FK, idItem_FK,
                            idusuario_FK1, idRegistro_FK):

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
            idCondicion_FK,
            idPrograma_FK,
            idItem_FK,
            idusuario_FK1,
            idRegistro_FK
        )

        try:
            cursor.execute(sql, datos)
            database.commit()
            return [cursor.rowcount, self]
        except Exception as e:
            print("Error al crear la autoevaluación:", e)
            database.rollback()
            return [0, self]

    def listarAutoevaluaciones(self):

        sql = """
        SELECT a.idAutoevaluacion,
               p.nombrePrograma,
               c.nombre,
               e.nombre_archivo,
               a.nota1,
               a.nota2,
               a.nota3,
               a.valortotal,
               a.idPrograma_FK,
               a.idRegistro_FK,
               i.item,
               CONCAT(u.nombreUsuario, ' ', u.apellidoUsuario)
        FROM autoevaluacion a
        INNER JOIN programas_formacion p ON p.idPrograma = a.idPrograma_FK
        INNER JOIN condiciones c ON c.idCondicion = a.idCondicion_FK
        LEFT JOIN evidencias e ON e.idEvidencia = a.idEvidencia_FK
        LEFT JOIN items i ON i.idItem = a.idItem_FK
        LEFT JOIN usuarios u ON u.idUsuario = a.idusuario_FK1
        ORDER BY a.idAutoevaluacion
        """

        cursor.execute(sql)
        return cursor.fetchall()

    def actualizarAutoevaluacion(self, idAutoevaluacion, nota1, nota2, nota3):

        notas = [n for n in (nota1, nota2, nota3) if n is not None]
        valortotal = round(sum(notas) / len(notas), 2) if notas else 0

        sql = """
        UPDATE autoevaluacion
        SET nota1 = %s,
            nota2 = %s,
            nota3 = %s,
            valortotal = %s
        WHERE idAutoevaluacion = %s
        """

        datos = (nota1, nota2, nota3, valortotal, idAutoevaluacion)

        try:
            cursor.execute(sql, datos)
            database.commit()
            return [cursor.rowcount, self]
        except Exception as e:
            print("Error al actualizar la autoevaluación:", e)
            database.rollback()
            return [0, self]

    def eliminarAutoevaluacion(self, idAutoevaluacion):

        sql = "DELETE FROM autoevaluacion WHERE idAutoevaluacion = %s"

        try:
            cursor.execute(sql, (idAutoevaluacion,))
            database.commit()
            return [cursor.rowcount, self]
        except Exception as e:
            print("Error al eliminar la autoevaluación:", e)
            database.rollback()
            return [0, self]
