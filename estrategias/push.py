from estrategias.base import EstrategiaNotificacion

class NotificacionPush(EstrategiaNotificacion):

    def enviar(self, usuario, mensaje):
        print(f"🔔 Push a {usuario.nombre}: {mensaje}")