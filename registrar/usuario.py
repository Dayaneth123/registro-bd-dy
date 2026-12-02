import datetime
import hashlib
import registrar.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Usuario:

<<<<<<< HEAD
    def __init__(self, nombreUsuario, apellidoUsuario, correoUsuario,
                 contrasenaUsuario, estadoUsuario, idrol_FK, idCentro_FK, idCargo_FK):
=======
    def __init__(self, nombreUsuario, apellidoUsuario, correoUsuario, contrasenaUsuario, estadoUsuario, idrol_FK, idCentro_FK, idCargo_FK):
>>>>>>> e86cfbd (docs: Se creo nueva carpeta __init__.py)

        self.nombreUsuario = nombreUsuario
        self.apellidoUsuario = apellidoUsuario
        self.correoUsuario = correoUsuario
        self.contrasenaUsuario = contrasenaUsuario
        self.estadoUsuario = estadoUsuario
        self.idrol_FK = idrol_FK
        self.idCentro_FK = idCentro_FK
        self.idCargo_FK = idCargo_FK

    def registrar(self):

        fecha = datetime.datetime.now()

        # Cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.contrasenaUsuario.encode('utf8'))

        # Consulta SQL
        sql = """
        INSERT INTO usuarios
        VALUES (null, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        usuario = (
            self.nombreUsuario,
            self.apellidoUsuario,
            self.correoUsuario,
            self.estadoUsuario,
            cifrado.hexdigest(),
            fecha,
            self.idrol_FK,
            self.idCentro_FK,
            self.idCargo_FK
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

        # Cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.contrasenaUsuario.encode('utf8'))

        # Consultar usuario
        sql = """
        SELECT * FROM usuarios
        WHERE correoUsuario = %s AND contrasenaUsuario = %s
        """

        usuario = (
            self.correoUsuario,
            cifrado.hexdigest()
        )

        cursor.execute(sql, usuario)
        result = cursor.fetchone()

        return result