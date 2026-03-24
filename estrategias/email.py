from estrategias.base import EstrategiaNotificacion

class NotificacionEmail(EstrategiaNotificacion):

    def enviar(self, usuario, mensaje):
        print(f"📧 Email a {usuario.nombre}: {mensaje}")