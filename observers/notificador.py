from core.observer import Observer
from factory.notificaciones_factory import NotificacionFactory

class Notificador(Observer):

    def __init__(self, usuario):
        self.usuario = usuario

    def actualizar(self, estado):
        estrategia = NotificacionFactory.crear_notificacion(self.usuario.canal_preferido)
        mensaje = f"Tu pedido ahora está en estado: {estado}"
        estrategia.enviar(self.usuario, mensaje)