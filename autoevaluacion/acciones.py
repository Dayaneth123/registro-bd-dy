import autoevaluacion.autoevaluacion as autoevaluacion


class AccionesAutoevaluacion:
    def __init__(self):
        pass

    def nueva_autoevaluacion(self):
        return autoevaluacion.Autoevaluacion(
            id_registro=None,
            id_programa=None,
            id_condicion=None,
            id_item=None,
            id_usuario=None
        )

    def elegir(self, lista, mensaje):
        try:
            opcion = int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número.")
            return None

        if opcion < 1 or opcion > len(lista):
            print("Opción no válida.")
            return None

        return lista[opcion - 1]

    def elegir_varios(self, lista, mensaje):
        entrada = input(mensaje).strip().lower()

        if entrada == "todos":
            return list(lista)

        elegidos = []
        for parte in entrada.split(","):
            try:
                opcion = int(parte)
            except ValueError:
                print(f"'{parte.strip()}' no es un número.")
                return None

            if opcion < 1 or opcion > len(lista):
                print(f"La opción {opcion} no es válida.")
                return None

            if lista[opcion - 1] not in elegidos:
                elegidos.append(lista[opcion - 1])

        return elegidos

    def resumir(self, texto, largo=110):
        texto = " ".join(str(texto).split())
        if len(texto) > largo:
            texto = texto[:largo].rstrip() + "..."
        return texto

    def fecha(self, valor):
        return valor.strftime("%d/%m/%Y") if valor else "Sin fecha"

    def crear(self):
        print("\n--- CREAR UNA AUTOEVALUACIÓN ---")
        autoevaluacion_nueva = self.nueva_autoevaluacion()

        registros = autoevaluacion_nueva.listar_registros()
        if not registros:
            print("\nNo hay registros calificados activos.")
            return

        print("\n========== REGISTROS CALIFICADOS ==========")
        for i, registro in enumerate(registros, start=1):
            print(f"{i}. Programa: {registro[1]} \n- Inicio autoevaluación: {self.fecha(registro[2])} \n- Fin autoevaluación: {self.fecha(registro[3])}")

        registro = self.elegir(registros, "Elija el registro calificado por su número: ")
        if registro is None:
            return

        condiciones = autoevaluacion_nueva.listar_condiciones()
        if not condiciones:
            print("\nNo hay condiciones registradas.")
            return

        print("\n========== CONDICIONES ==========")
        for i, condicion in enumerate(condiciones, start=1):
            print(f"{i}. {condicion[1]}")

        condicion = self.elegir(condiciones, "Elija la condición por su número: ")
        if condicion is None:
            return

        autoevaluacion_nueva.id_condicion = condicion[0]
        items = autoevaluacion_nueva.listar_items()
        if not items:
            print("\nEsa condición no tiene ítems registrados.")
            return

        print(f"\n========== ÍTEMS DE: {condicion[1]} ==========")
        for i, item in enumerate(items, start=1):
            print(f"{i}. {self.resumir(item[1])}")

        items_elegidos = self.elegir_varios(
            items, "Elija los ítems separados por coma (ej: 1,3) o escriba 'todos': "
        )
        if not items_elegidos:
            return

        autoevaluacion_nueva.id_programa = registro[4]
        evidencias = autoevaluacion_nueva.listar_evidencias()

        evidencia = None
        if evidencias:
            print("\n========== EVIDENCIAS ==========")
            for i, ev in enumerate(evidencias, start=1):
                print(f"{i}. {ev[1]} ({ev[2] if ev[2] else 'sin tipo'}) - cargada el {self.fecha(ev[3])}")

            evidencia = self.elegir(evidencias, "Elija la evidencia por su número: ")
            if evidencia is None:
                return
        else:
            print("\nEsa condición todavía no tiene evidencias para este programa.")

        usuarios = autoevaluacion_nueva.listar_usuarios()
        if not usuarios:
            print("\nNo hay usuarios activos.")
            return

        print("\n========== EVALUADORES ==========")
        for i, usuario in enumerate(usuarios, start=1):
            print(f"{i}. {usuario[1]} {usuario[2]} ({usuario[3]})")

        evaluador = self.elegir(usuarios, "Elija el usuario que va a evaluar: ")
        if evaluador is None:
            return

        creadas = 0
        for item in items_elegidos:
            autoevaluacion_nueva = autoevaluacion.Autoevaluacion(
                id_registro=registro[0],
                id_programa=registro[4],
                id_condicion=condicion[0],
                id_item=item[0],
                id_usuario=evaluador[0],
                id_evidencia=evidencia[0] if evidencia else None
            )

            resultado = autoevaluacion_nueva.crear()
            if resultado[0] >= 1:
                creadas += 1

        if creadas >= 1:
            print(f"\nSe crearon {creadas} autoevaluación(es) correctamente.")
            print("\n******************************************")
            print(f"Usuario que evalúa: {evaluador[1]} {evaluador[2]}")
            print(f"Programa:           {registro[1]}")
            print(f"Condición:          {condicion[1]}")
            print(f"Evidencia:          {evidencia[1] if evidencia else 'Sin evidencia'}")
            for item in items_elegidos:
                print(f"Ítem:               {self.resumir(item[1], 200)}")
            print("******************************************")
        else:
            print("\nNo se pudo crear la autoevaluación.")

    def mostrar(self):
        print("Mostrando las autoevaluaciones...")
        autoevaluacion_nueva = self.nueva_autoevaluacion()
        autoevaluaciones = autoevaluacion_nueva.mostrar()

        if not autoevaluaciones:
            print("\nNo hay autoevaluaciones creadas.")
            return

        for a in autoevaluaciones:
            print("\n******************************************")
            print(f"ID Autoevaluación: {a[0]}")
            print(f"Usuario que evalúa: {a[1] if a[1] else 'Sin asignar'}")
            print(f"Programa: {a[2]}")
            print(f"Condición: {a[3]}")
            print(f"Ítem: {self.resumir(a[4], 200) if a[4] else 'Sin ítem'}")
            print(f"Evidencia: {a[5] if a[5] else 'Sin evidencia'}")
            print(f"Notas: N1={a[6]} | N2={a[7]} | N3={a[8]}")
            print(f"Valor Total: {a[9]}")
            print("******************************************")
