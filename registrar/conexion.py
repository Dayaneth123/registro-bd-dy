import mysql.connector

def conectar():
    database = mysql.connector.connect(
        host ="localhost",
        user="root",
        password="root",
        database="autoevaluaprofe2",
        port=3306
    )

    cursor = database.cursor(buffered=True)

    return[database, cursor]

