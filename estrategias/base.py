from abc import ABC, abstractmethod

class EstrategiaNotificacion(ABC):

    @abstractmethod
    def enviar(self, usuario, mensaje):
        pass