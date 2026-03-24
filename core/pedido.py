class Pedido:

    def __init__(self, id_pedido):
        self.id_pedido = id_pedido
        self._observadores = []
        self._estado = None

    def agregar_observador(self, observador):
        self._observadores.append(observador)

    def cambiar_estado(self, estado, notificar=True):
        print(f"\n📦 Pedido {self.id_pedido} → {estado}")
        self._estado = estado

        if notificar:
            self.notificar()

    def notificar(self):
        for obs in self._observadores:
            obs.actualizar(self._estado)