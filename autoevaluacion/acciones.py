import registrocalificado.acciones as accionesRegistro


class AccionesAutoevaluacion:

    def registrarAutoevaluacion(self, usuario):
        # Mismo flujo del menú: programa -> condición -> ítem -> usuario que evalúa
        accionesRegistro.AccionesRegistroCalificado().crear_autoevaluacion(usuario)
