import registrar.conexion as conexion
import registrocalificado.registrocalificado as modeloRegistro

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class AccionesEvaluador:

    def verEvidencias(self, usuario):
        sql = """
        SELECT e.idEvidencia,
               e.nombre_archivo,
               e.tipo_archivo,
               e.fecha_carga,
               p.nombrePrograma,
               c.nombre AS condicion
        FROM evidencias e
        INNER JOIN programas_formacion p ON p.idPrograma = e.idPrograma_FK
        INNER JOIN condiciones c ON c.idCondicion = e.idCondicion_FK
        """
        cursor.execute(sql)
        evidencias = cursor.fetchall()

        if not evidencias:
            print("\nNo hay evidencias registradas.")
            return

        print("\n=== EVIDENCIAS REGISTRADAS ===")
        for ev in evidencias:
            print(
                f"ID: {ev[0]} | Archivo: {ev[1]} ({ev[2]}) | "
                f"Fecha: {ev[3]} | Programa: {ev[4]} | Condición: {ev[5]}"
            )

    def evaluarAutoevaluacion(self, usuario):
        id_evaluador = usuario[0]

        sql = """
        SELECT a.idAutoevaluacion,
               p.nombrePrograma,
               c.nombre AS condicion,
               a.nota1,
               a.nota2,
               a.nota3,
               a.valortotal
        FROM autoevaluacion a
        INNER JOIN programas_formacion p ON p.idPrograma = a.idPrograma_FK
        INNER JOIN condiciones c ON c.idCondicion = a.idCondicion_FK
        """
        cursor.execute(sql)
        registros = cursor.fetchall()

        if not registros:
            print("\nNo hay autoevaluaciones para evaluar.")
            return

        print("\n=== AUTOEVALUACIONES DISPONIBLES ===")
        for idx, r in enumerate(registros, start=1):
            print(
                f"{idx}. ID {r[0]} | {r[1]} | Condición: {r[2]} | "
                f"Notas: ({r[3]}, {r[4]}, {r[5]}) | Total: {r[6]}"
            )

        try:
            opcion = int(input("\nSelecciona el número de autoevaluación a calificar: "))
            elegida = registros[opcion - 1]
            nota = float(input("Ingresa la calificación (ej. 4.5): "))
            casilla = input("¿En qué nota guardar? (1, 2 o 3) [default 1]: ").strip()
        except (ValueError, IndexError):
            print("\nEntrada no válida.")
            return

        col_nota = {"1": "nota1", "2": "nota2", "3": "nota3"}.get(casilla, "nota1")
        col_usr = {"1": "idusuario_FK1", "2": "idusuario_FK2", "3": "idusuario_FK3"}.get(casilla, "idusuario_FK1")

        n1 = nota if col_nota == "nota1" else elegida[3]
        n2 = nota if col_nota == "nota2" else elegida[4]
        n3 = nota if col_nota == "nota3" else elegida[5]
        notas_validas = [x for x in (n1, n2, n3) if x is not None]
        total = round(sum(notas_validas) / len(notas_validas), 2) if notas_validas else 0.0

        update_sql = f"""
        UPDATE autoevaluacion
        SET {col_nota} = %s,
            {col_usr} = %s,
            valortotal = %s
        WHERE idAutoevaluacion = %s
        """
        try:
            cursor.execute(update_sql, (nota, id_evaluador, total, elegida[0]))
            database.commit()
            print(f"\nEvaluación guardada. Nuevo promedio/total: {total}")
        except Exception as e:
            database.rollback()
            print(f"\nError al guardar evaluación: {e}")

    def verMisAutoevaluaciones(self, usuario):
        sql = """
        SELECT a.idAutoevaluacion,
               p.nombrePrograma,
               c.nombre AS condicion,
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
        LEFT JOIN evidencias e ON e.idEvidencia = a.idEvidencia_FK
        WHERE a.idusuario_FK1 = %s
           OR a.idusuario_FK2 = %s
           OR a.idusuario_FK3 = %s
        ORDER BY a.idAutoevaluacion
        """
        try:
            cursor.execute(sql, (usuario[0], usuario[0], usuario[0]))
            filas = cursor.fetchall()
        except Exception as e:
            print(f"\nError al consultar tus autoevaluaciones: {e}")
            return

        if not filas:
            print("\nNo tienes autoevaluaciones asignadas.")
            return

        print("\n=== MIS AUTOEVALUACIONES ASIGNADAS ===")
        for f in filas:
            item = " ".join(str(f[3]).split()) if f[3] else "Sin ítem"
            print("\n******************************************")
            print(f"ID Autoevaluación: {f[0]}")
            print(f"Programa:  {f[1]}")
            print(f"Condición: {f[2]}")
            print(f"Ítem:      {item}")
            print(f"Evidencia: {f[4] if f[4] else 'Sin evidencia'}")
            print(f"Notas: N1={self._nota(f[5])} | N2={self._nota(f[6])} | N3={self._nota(f[7])}")
            print(f"Total: {self._nota(f[8])}")
            print("******************************************")

    def verAutoevaluaciones(self, usuario):
        sql = """
        SELECT a.idAutoevaluacion,
               p.nombrePrograma,
               c.nombre AS condicion,
               e.nombre_archivo,
               a.nota1,
               a.nota2,
               a.nota3,
               a.valortotal,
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
        try:
            cursor.execute(sql)
            filas = cursor.fetchall()
        except Exception as e:
            print(f"\nError al consultar las autoevaluaciones: {e}")
            return

        if not filas:
            print("\nNo hay autoevaluaciones registradas.")
            return

        print("\n=== AUTOEVALUACIONES ===")
        for f in filas:
            print("\n******************************************")
            print(f"ID Autoevaluación: {f[0]}")
            print(f"Programa:  {f[1]}")
            print(f"Condición: {f[2]}")
            print(f"Ítem:      {' '.join(str(f[8]).split()) if f[8] else 'Sin ítem'}")
            print(f"Evalúa:    {f[9] if f[9] else 'Sin asignar'}")
            print(f"Evidencia: {f[3] if f[3] else 'Sin evidencia'}")
            print(f"Notas: N1={self._nota(f[4])} | N2={self._nota(f[5])} | N3={self._nota(f[6])}")
            print(f"Total: {self._nota(f[7])}")
            print("******************************************")

    def subirEvidencia(self, usuario):
        print(f"\nOK {usuario[2]}!! Vamos a subir una evidencia....")

        registro = modeloRegistro.RegistroCalificado()

        try:
            programas = registro.listarProgramas()
            condiciones = registro.listarCondiciones()
        except Exception as e:
            print(f"\nError al consultar programas o condiciones: {e}")
            return

        if not programas or not condiciones:
            print("\nFaltan programas o condiciones registradas.")
            return

        print("\nProgramas disponibles:")
        for numero, p in enumerate(programas, start=1):
            print(f"  {numero}. {p[1]}")

        try:
            eleccion_p = int(input("\nDigita el número del programa: "))
            if eleccion_p < 1:
                raise IndexError
            idPrograma = programas[eleccion_p - 1][0]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        print("\nCondiciones disponibles:")
        for numero, c in enumerate(condiciones, start=1):
            print(f"  {numero}. {c[1]}")

        try:
            eleccion_c = int(input("\nDigita el número de la condición: "))
            if eleccion_c < 1:
                raise IndexError
            idCondicion = condiciones[eleccion_c - 1][0]
        except (ValueError, IndexError):
            print("\nOpción no válida.")
            return

        nombre_archivo = input("Nombre del archivo: ").strip()
        ruta_archivo = input("Ruta del archivo: ").strip()
        tipo_archivo = input("Tipo de archivo (pdf, docx, xlsx, imagen): ").strip()

        if not nombre_archivo or not ruta_archivo:
            print("\nEl nombre y la ruta del archivo son obligatorios.")
            return

        # usuario[0] = idUsuario | usuario[8] = idCentro_FK
        subir = registro.subirEvidencia(
            nombre_archivo,
            ruta_archivo,
            tipo_archivo,
            idCondicion,
            usuario[0],
            idPrograma,
            usuario[8]
        )

        if subir[0] >= 1:
            print("\nEvidencia subida correctamente.")
        else:
            print("\nNo se pudo subir la evidencia.")

    def mostrarResultado(self, usuario):
        sql = """
        SELECT p.nombrePrograma,
               COUNT(a.idAutoevaluacion),
               ROUND(AVG(a.valortotal), 2),
               MIN(a.valortotal),
               MAX(a.valortotal)
        FROM autoevaluacion a
        INNER JOIN programas_formacion p ON p.idPrograma = a.idPrograma_FK
        GROUP BY p.idPrograma, p.nombrePrograma
        ORDER BY p.nombrePrograma
        """
        try:
            cursor.execute(sql)
            filas = cursor.fetchall()
            cursor.execute("SELECT ROUND(AVG(valortotal), 2) FROM autoevaluacion")
            general = cursor.fetchone()
        except Exception as e:
            print(f"\nError al consultar los resultados: {e}")
            return

        if not filas:
            print("\nNo hay resultados de autoevaluación.")
            return

        print("\n=== RESULTADOS POR PROGRAMA ===")
        for f in filas:
            print("\n******************************************")
            print(f"Programa: {f[0]}")
            print(f"Autoevaluaciones: {f[1]}")
            print(f"Promedio: {self._nota(f[2])} | Mínimo: {self._nota(f[3])} | Máximo: {self._nota(f[4])}")
            print("******************************************")

        if general and general[0] is not None:
            print(f"\nPromedio general: {self._nota(general[0])}")

    @staticmethod
    def _nota(valor):
        return "-" if valor is None else valor
