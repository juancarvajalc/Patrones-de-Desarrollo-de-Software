from estrategias.email import NotificacionEmail
from estrategias.sms import NotificacionSMS
from estrategias.push import NotificacionPush

class NotificacionFactory:

    @staticmethod
    def crear_notificacion(tipo):

        if tipo == "email":
            return NotificacionEmail()
        elif tipo == "sms":
            return NotificacionSMS()
        elif tipo == "push":
            return NotificacionPush()
        else:
            raise ValueError("Tipo de notificación no válido")