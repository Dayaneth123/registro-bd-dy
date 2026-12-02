import mysql.connector

def conectar():
    database = mysql.connector.connect(
        host ="localhost",
        user="root",
<<<<<<< HEAD
        password="",
        database="autoevaluaprofe1",
=======
        password="root",
        database="autoevaluaprofe2",
>>>>>>> e86cfbd (docs: Se creo nueva carpeta __init__.py)
        port=3306
    )

    cursor = database.cursor(buffered=True)

    return[database, cursor]

