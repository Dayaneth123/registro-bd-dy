import evaluadores.evaluador as evaluador


class AccionesEvaluador:

    def __init__(self):
        self.evaluador = evaluador.AccionesEvaluador()

    def ver_mis_autoevaluaciones(self, usuario):
        print("Mostrando tus autoevaluaciones asignadas...")
        self.evaluador.verMisAutoevaluaciones(usuario)

    def mirar_evidencias(self, usuario=None):
        print("Mostrando las evidencias...")
        self.evaluador.verEvidencias(usuario)

    def realizar_evidencia(self, usuario):
        # usuario[0] = idUsuario | usuario[8] = idCentro_FK
        print("Realizando una evidencia...")
        self.evaluador.subirEvidencia(usuario)

    def mostrar_resultado(self, usuario):
        print("Mostrando el resultado...")
        self.evaluador.verAutoevaluaciones(usuario)
        self.evaluador.mostrarResultado(usuario)
