import datetime
import hashlib
import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Usuario:

    def __init__(self, nombreUsuario, apellidoUsuario, correoUsuario,
                 contrasenaUsuario, estadoUsuario, idrol_FK,
                 idCentro_FK, idCargo_FK, idAria_FK):

        self.nombreUsuario = nombreUsuario
        self.apellidoUsuario = apellidoUsuario
        self.correoUsuario = correoUsuario
        self.contrasenaUsuario = contrasenaUsuario
        self.estadoUsuario = 1
        self.idrol_FK = idrol_FK
        self.idCentro_FK = idCentro_FK
        self.idCargo_FK = idCargo_FK
        self.idAria_FK = idAria_FK

    def registrar(self):

        fecha = datetime.datetime.now()

        cifrado = hashlib.sha256()
        cifrado.update(self.contrasenaUsuario.encode('utf8'))
        contrasena = cifrado.hexdigest()

        sql = """
        INSERT INTO usuarios(
            fecha_registroUsuario,
            nombreUsuario,
            apellidoUsuario,
            correoUsuario,
            contrasenaUsuario,
            estadoUsuario,
            idrol_FK,
            idCentro_FK,
            idCargo_FK,
            idAria_FK
        )
        VALUES (%s, %s, %s, %s, %s, 1, %s, %s, %s, %s)
        """

        usuario = (
            fecha,
            self.nombreUsuario,
            self.apellidoUsuario,
            self.correoUsuario,
            contrasena,
            self.idrol_FK,
            self.idCentro_FK,
            self.idCargo_FK,
            self.idAria_FK
        )

        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
        except Exception as e:
            print("Error al registrar usuario:", e)
            database.rollback()
            result = [0, self]

        return result

    def identificar(self):

        cifrado = hashlib.sha256()
        cifrado.update(self.contrasenaUsuario.encode('utf8'))
        contrasena_sha = cifrado.hexdigest()

        sql = """
        SELECT u.*, r.nombrerol, c.nombreCargo
        FROM usuarios u
        LEFT JOIN roles r ON r.idRol = u.idrol_FK
        LEFT JOIN cargo c ON c.idcargo = u.idCargo_FK
        WHERE u.correoUsuario = %s
        AND (u.contrasenaUsuario = %s OR u.contrasenaUsuario = %s)
        AND u.estadoUsuario = 1
        """

        usuario = (
            self.correoUsuario,
            contrasena_sha,
            self.contrasenaUsuario
        )

        cursor.execute(sql, usuario)
        result = cursor.fetchone()

        return result
