import usuarios.conexion as conexion
connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class RegistroCalificado:

    def __init__(self, fecha_expedicion, fecha_vencimiento, estado, id_programa, id_registro=None):
        self.fecha_expedicion = fecha_expedicion
        self.fecha_vencimiento = fecha_vencimiento
        self.estado = estado
        self.id_programa = id_programa
        self.id_registro = id_registro

    def agregar(self):
        sql = "INSERT INTO registrocalificado (fechaExpedicion, fechaVencimiento, estado, id_programa_FK) VALUES (%s, %s, %s, %s)"
        registro = (self.fecha_expedicion, self.fecha_vencimiento, self.estado, self.id_programa)

        try:
            cursor.execute(sql, registro)
            database.commit()
            result = [cursor.rowcount, self]
        except Exception as e:
            database.rollback()
            print(f"Error al guardar el registro calificado: {e}")
            result = [0, self]

        return result

    def listar_programas(self):
        cursor.execute("SELECT id_programas, nombrePrograma FROM programas")
        return cursor.fetchall()

    def listar(self):
        cursor.execute("SELECT r.id_registrocalificado, p.nombrePrograma, r.estado, r.fechaExpedicion, r.fechaVencimiento "
                       "FROM registrocalificado r "
                       "INNER JOIN programas p ON r.id_programa_FK = p.id_programas")
        return cursor.fetchall()

    def mostrar(self):
        result = [0, self]

        try:
            registros = self.listar()

            if not registros:
                print("No hay registros calificados. ")
                return result

            print("\n========== REGISTROS CALIFICADOS ==========")
            for i, registro in enumerate(registros, start=1):
                print(f"{i}. Programa: {registro[1]} \n- Estado: {registro[2]} \n- Expedición: {registro[3]} \n- Vencimiento: {registro[4]}")

                cursor.execute("SELECT u.nombre, u.apellidos "
                               "FROM asignacion_de_evaluador a "
                               "INNER JOIN usuarios u ON a.id_usuario_FK = u.id_usuario "
                               "WHERE a.id_registrocalificado_FK = %s", (registro[0],))
                evaluadores = cursor.fetchall()

                if evaluadores:
                    for evaluador in evaluadores:
                        print(f"Evaluador: {evaluador[0]} {evaluador[1]}")
                else:
                    print("Sin evaluadores asignados.")

            result = [len(registros), self]

        except Exception as e:
            print(f"Error al consultar los registros calificados: {e}")

        return result

    def eliminar(self):
        try:
            cursor.execute("DELETE FROM asignacion_de_evaluador WHERE id_registrocalificado_FK = %s", (self.id_registro,))
            cursor.execute("DELETE FROM registrocalificado WHERE id_registrocalificado = %s", (self.id_registro,))
            database.commit()
            result = [cursor.rowcount, self]
        except Exception as e:
            database.rollback()
            print(f"Error al eliminar el registro calificado: {e}")
            result = [0, self]

        return result

    def asignar(self):
        result = [0, self]

        try:
            # 1. Mostrar los registros calificados y su programa
            cursor.execute("SELECT r.id_registrocalificado, p.nombrePrograma, r.estado "
                           "FROM registrocalificado r "
                           "INNER JOIN programas p ON r.id_programa_FK = p.id_programas")
            registros = cursor.fetchall()

            if not registros:
                print("No hay registros calificados.")
                return result

            print("\n========== REGISTROS CALIFICADOS ==========")
            for i, registro in enumerate(registros, start=1):
                print(f"{i}. Programa: {registro[1]} \n- Estado: {registro[2]}")

            opcion = int(input("Elija el registro calificado por su número: "))
            if opcion < 1 or opcion > len(registros):
                print("Opción no válida.")
                return result
            registro_id = registros[opcion - 1][0]
            programa_nombre = registros[opcion - 1][1]

            # 2. Mostrar los usuarios con rol Evaluador
            cursor.execute("SELECT u.id_usuario, u.nombre, u.apellidos "
                           "FROM usuarios u "
                           "INNER JOIN rol r ON u.idRol_FK = r.id_rol "
                           "WHERE r.nombre = %s", ("Evaluador",))
            evaluadores = cursor.fetchall()

            if not evaluadores:
                print("No hay usuarios con el rol Evaluador.")
                return result

            print("\n========== EVALUADORES ==========")
            for i, evaluador in enumerate(evaluadores, start=1):
                print(f"Persona {i}. {evaluador[1]} {evaluador[2]}")

            opcion = int(input("Elija el evaluador por su número: "))
            if opcion < 1 or opcion > len(evaluadores):
                print("Opción no válida.")
                return result
            usuario_id = evaluadores[opcion - 1][0]
            usuario_nombre = evaluadores[opcion - 1][1]

            # 3. Verificar que no esté asignado ya
            cursor.execute("SELECT id_evaluador_registro FROM asignacion_de_evaluador "
                           "WHERE id_registrocalificado_FK = %s AND id_usuario_FK = %s",
                           (registro_id, usuario_id))
            if cursor.fetchone():
                print(f"El evaluador '{usuario_nombre}' ya está asignado a este registro.")
                return result

            # 4. Asignar el evaluador al registro calificado
            cursor.execute("INSERT INTO asignacion_de_evaluador (id_registrocalificado_FK, id_usuario_FK) "
                           "VALUES (%s, %s)", (registro_id, usuario_id))
            database.commit()

            print(f"Evaluador '{usuario_nombre}' asignado al registro del programa '{programa_nombre}'.")
            result = [cursor.rowcount, self]

        except ValueError:
            print("Debe ingresar un número.")
        except Exception as e:
            database.rollback()
            print(f"Error al asignar: {e}")

        return result

    def ver_programas(self):
        result = [0, self]

        try:
            cursor.execute("SELECT p.nombrePrograma, p.nivel, p.modalidad, p.duracion, a.nombreArea "
                           "FROM programas p "
                           "LEFT JOIN areas a ON p.idArea_FK = a.id_areas")
            programas = cursor.fetchall()

            if not programas:
                print("No hay programas de formación registrados.")
                return result
            
            print("\n========== PROGRAMAS DE FORMACIÓN ==========")
            for i, programa in enumerate(programas, start=1):
                area = programa[4] if programa[4] else "Sin área"
                print(f"{i}. {programa[0]} \n - Nivel: {programa[1]} \n - Modalidad: {programa[2]} \n - Duración: {programa[3]} \n - Área: {area}")

            result = [len(programas), self]

        except Exception as e:
            print(f"Error al consultar los programas: {e}")

        return result

    def crear_autoevaluacion(self):
        result = [0, self]

        try:
            # 1. Mostrar los registros calificados que aún no tienen autoevaluación
            cursor.execute("SELECT r.id_registrocalificado, p.nombrePrograma, r.estado "
                           "FROM registrocalificado r "
                           "INNER JOIN programas p ON r.id_programa_FK = p.id_programas "
                           "WHERE r.id_evaluacion_FK IS NULL")
            registros = cursor.fetchall()

            if not registros:
                print("No hay registros calificados sin autoevaluación.")
                return result

            print("\n========== REGISTROS CALIFICADOS SIN AUTOEVALUACIÓN ==========")
            for i, registro in enumerate(registros, start=1):
                print(f"{i}. Programa: {registro[1]}  \n- Estado: {registro[2]}")

            opcion = int(input("Elija el registro calificado por su número: "))
            if opcion < 1 or opcion > len(registros):
                print("Opción no válida.")
                return result
            registro_id = registros[opcion - 1][0]
            programa_nombre = registros[opcion - 1][1]

            # 2. Pedir los datos de la autoevaluación
            nombre = input("Ingrese el nombre de la autoevaluación: ")
            fecha_inicio = input("Ingrese la fecha de inicio (YYYY-MM-DD): ")
            fecha_fin = input("Ingrese la fecha de fin (YYYY-MM-DD): ")

            if fecha_fin < fecha_inicio:
                print("La fecha de fin no puede ser anterior a la fecha de inicio.")
                return result

            # 3. Guardar la autoevaluación y relacionarla con el registro calificado
            cursor.execute("INSERT INTO evaluacion (nombreEvaluacion, fechaInicio, fechaFin) "
                           "VALUES (%s, %s, %s)", (nombre, fecha_inicio, fecha_fin))
            evaluacion_id = cursor.lastrowid
            cursor.execute("UPDATE registrocalificado SET id_evaluacion_FK = %s "
                           "WHERE id_registrocalificado = %s", (evaluacion_id, registro_id))
            database.commit()

            print(f"Autoevaluación '{nombre}' creada para el programa '{programa_nombre}'.")
            result = [cursor.rowcount, self]

        except ValueError:
            print("Debe ingresar un número.")
        except Exception as e:
            database.rollback()
            print(f"Error al crear la autoevaluación: {e}")

        return result

    def subir_evidencia(self):
        result = [0, self]

        try:
            # 1. Mostrar las autoevaluaciones que aún no tienen evidencia
            cursor.execute("SELECT e.id_evaluacion, e.nombreEvaluacion, p.nombrePrograma "
                           "FROM evaluacion e "
                           "INNER JOIN registrocalificado r ON r.id_evaluacion_FK = e.id_evaluacion "
                           "INNER JOIN programas p ON r.id_programa_FK = p.id_programas "
                           "WHERE e.id_evidencia_FK IS NULL")
            evaluaciones = cursor.fetchall()

            if not evaluaciones:
                print("No hay autoevaluaciones pendientes de evidencia.")
                return result

            print("\n========== AUTOEVALUACIONES ==========")
            for i, evaluacion in enumerate(evaluaciones, start=1):
                print(f"{i}. {evaluacion[1]} \n- Programa: {evaluacion[2]}")

            opcion = int(input("Elija la autoevaluación por su número: "))
            if opcion < 1 or opcion > len(evaluaciones):
                print("Opción no válida.")
                return result
            evaluacion_id = evaluaciones[opcion - 1][0]

            # 2. Mostrar las condiciones
            cursor.execute("SELECT id_condicion, nombreCondicion FROM condicion")
            condiciones = cursor.fetchall()

            if not condiciones:
                print("No hay condiciones registradas.")
                return result

            print("\n========== CONDICIONES ==========")
            for i, condicion in enumerate(condiciones, start=1):
                print(f"{i}. {condicion[1]}")

            opcion = int(input("Elija la condición por su número: "))
            if opcion < 1 or opcion > len(condiciones):
                print("Opción no válida.")
                return result
            condicion_id = condiciones[opcion - 1][0]

            # 3. Guardar la evidencia y relacionarla con la autoevaluación
            nombre = input("Ingrese el nombre de la evidencia: ")

            cursor.execute("INSERT INTO evidencias (nombre_evidencia, idCondicion_FK) "
                           "VALUES (%s, %s)", (nombre, condicion_id))
            evidencia_id = cursor.lastrowid
            cursor.execute("UPDATE evaluacion SET id_evidencia_FK = %s "
                           "WHERE id_evaluacion = %s", (evidencia_id, evaluacion_id))
            database.commit()

            print(f"Evidencia '{nombre}' subida exitosamente.")
            result = [cursor.rowcount, self]

        except ValueError:
            print("Debe ingresar un número.")
        except Exception as e:
            database.rollback()
            print(f"Error al subir la evidencia: {e}")

        return result