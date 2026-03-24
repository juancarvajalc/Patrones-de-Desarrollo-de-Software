from core.pedido import Pedido
from observers.notificador import Notificador
from models.usuario import Usuario

def main():

    # Crear usuarios
    usuario1 = Usuario("Juan", "email")
    usuario2 = Usuario("Ana", "sms")
    usuario3 = Usuario("Carlos", "push")

    # Crear pedido
    pedido = Pedido(999)

    # Suscribir observadores
    pedido.agregar_observador(Notificador(usuario1))
    pedido.agregar_observador(Notificador(usuario2))
    pedido.agregar_observador(Notificador(usuario3))

    print("🚀 Sistema de Notificaciones iniciado")
    print("Escribe el estado del pedido o 'salir' para terminar\n")

    while True:

        print("\n1. Cambiar estado")
        print("2. Notificar manualmente")
        print("3. Salir")

        opcion = input("👉 Selecciona opción: ")

        if opcion == "1":
            estado = input("Nuevo estado: ")
            pedido.cambiar_estado(estado, notificar=False)

        elif opcion == "2":
            pedido.notificar()

        elif opcion == "3":
            break


if __name__ == "__main__":
    main()