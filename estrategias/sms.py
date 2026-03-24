from estrategias.base import EstrategiaNotificacion

class NotificacionSMS(EstrategiaNotificacion):

    def enviar(self, usuario, mensaje):
        print(f"📱 SMS a {usuario.nombre}: {mensaje}")