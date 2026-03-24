# Sistema de Notificaciones de Pedidos 📦

Proyecto desarrollado para la asignatura **Patrones de Desarrollo de Software** de la Universidad de Asturias.

## 📋 Descripción

Sistema de notificaciones que permite gestionar el estado de pedidos y notificar a los usuarios a través de diferentes canales de comunicación (Email, SMS, Push). El proyecto implementa tres patrones de diseño fundamentales para demostrar buenas prácticas de arquitectura de software.

## 🎯 Patrones de Diseño Implementados

### 1. **Observer (Observador)**
- **Ubicación**: `core/observer.py`, `core/pedido.py`, `observers/notificador.py`
- **Propósito**: Permite que múltiples observadores (notificadores) se suscriban a un pedido y sean notificados automáticamente cuando cambia su estado.
- **Ventajas**: 
  - Desacoplamiento entre el pedido y los notificadores
  - Fácil adición de nuevos observadores
  - Notificación automática a todos los interesados

### 2. **Strategy (Estrategia)**
- **Ubicación**: `estrategias/`
- **Propósito**: Encapsula diferentes algoritmos de notificación (Email, SMS, Push) permitiendo intercambiarlos dinámicamente según las preferencias del usuario.
- **Ventajas**:
  - Cada estrategia de notificación está aislada
  - Fácil adición de nuevos canales de notificación
  - Cumple con el principio Open/Closed

### 3. **Factory (Fábrica)**
- **Ubicación**: `factory/notificaciones_factory.py`
- **Propósito**: Centraliza la creación de objetos de notificación según el tipo solicitado.
- **Ventajas**:
  - Simplifica la creación de objetos
  - Oculta la lógica de instanciación
  - Facilita el mantenimiento

## 📁 Estructura del Proyecto

```
.
├── main.py                          # Punto de entrada de la aplicación
├── core/
│   ├── observer.py                  # Interfaz abstracta Observer
│   └── pedido.py                    # Clase Pedido (Subject del patrón Observer)
├── estrategias/
│   ├── base.py                      # Interfaz abstracta EstrategiaNotificacion
│   ├── email.py                     # Estrategia de notificación por Email
│   ├── sms.py                       # Estrategia de notificación por SMS
│   └── push.py                      # Estrategia de notificación Push
├── factory/
│   └── notificaciones_factory.py    # Factory para crear estrategias de notificación
├── models/
│   └── usuario.py                   # Modelo de Usuario
└── observers/
    └── notificador.py               # Observador concreto que notifica a usuarios
```

## 🚀 Cómo Usar

### Requisitos Previos
- Python 3.9+

### Instalación y Ejecución

1. Clona o descarga el repositorio
2. Navega al directorio del proyecto
3. Ejecuta el programa:

```bash
python main.py
```

### Uso del Sistema

Al ejecutar el programa, verás un menú interactivo con las siguientes opciones:

```
1. Cambiar estado    → Modifica el estado del pedido
2. Notificar manualmente → Envía notificaciones a todos los observadores
3. Salir            → Termina el programa
```

#### Ejemplo de Uso:

```python
# El sistema crea 3 usuarios con diferentes preferencias de notificación
usuario1 = Usuario("Juan", "email")   # Recibirá notificaciones por Email
usuario2 = Usuario("Ana", "sms")      # Recibirá notificaciones por SMS
usuario3 = Usuario("Carlos", "push")  # Recibirá notificaciones Push

# Se crea un pedido y se suscriben los observadores
pedido = Pedido(999)
pedido.agregar_observador(Notificador(usuario1))
pedido.agregar_observador(Notificador(usuario2))
pedido.agregar_observador(Notificador(usuario3))

# Al cambiar el estado, todos los observadores son notificados
pedido.cambiar_estado("En preparación")
# Salida:
# 📧 Email a Juan: Tu pedido ahora está en estado: En preparación
# 📱 SMS a Ana: Tu pedido ahora está en estado: En preparación
# 🔔 Push a Carlos: Tu pedido ahora está en estado: En preparación
```

## 🔧 Flujo de Funcionamiento

1. **Creación**: Se crean usuarios con sus canales de notificación preferidos
2. **Suscripción**: Los notificadores se suscriben al pedido como observadores
3. **Cambio de Estado**: Cuando el pedido cambia de estado, notifica a todos sus observadores
4. **Notificación**: Cada notificador usa el Factory para obtener la estrategia correcta
5. **Envío**: La estrategia correspondiente envía el mensaje por el canal adecuado

## 📚 Conceptos Clave

### Clases Principales

- **`Pedido`**: Subject del patrón Observer. Mantiene una lista de observadores y los notifica cuando cambia su estado.
- **`Observer`**: Interfaz abstracta que define el método `actualizar()`.
- **`Notificador`**: Observador concreto que reacciona a los cambios de estado del pedido.
- **`EstrategiaNotificacion`**: Interfaz abstracta para las diferentes estrategias de notificación.
- **`NotificacionFactory`**: Fábrica que crea instancias de estrategias de notificación.
- **`Usuario`**: Modelo que representa a un usuario con su canal de notificación preferido.

## 🎓 Propósito Académico

Este proyecto fue desarrollado como parte de la asignatura de Patrones de Desarrollo de Software para:

- Demostrar la aplicación práctica de patrones de diseño
- Mostrar cómo los patrones resuelven problemas reales de diseño
- Practicar principios SOLID
- Mejorar la mantenibilidad y escalabilidad del código

## 🔄 Extensibilidad

El diseño del sistema permite fácilmente:

### Agregar nuevos canales de notificación:

```python
# 1. Crear nueva estrategia en estrategias/whatsapp.py
class NotificacionWhatsApp(EstrategiaNotificacion):
    def enviar(self, usuario, mensaje):
        print(f"💬 WhatsApp a {usuario.nombre}: {mensaje}")

# 2. Actualizar el Factory
def crear_notificacion(tipo):
    if tipo == "whatsapp":
        return NotificacionWhatsApp()
    # ... resto de tipos
```

### Agregar nuevos observadores:

```python
# Crear un nuevo tipo de observador
class RegistroHistorico(Observer):
    def actualizar(self, estado):
        # Guardar el cambio en una base de datos
        pass

# Suscribirlo al pedido
pedido.agregar_observador(RegistroHistorico())
```

## 📝 Notas

- El sistema actualmente simula el envío de notificaciones mediante impresión en consola
- Los emojis mejoran la visualización de los diferentes tipos de notificaciones
- El código sigue los principios SOLID y las mejores prácticas de Python

## 👨‍💻 Autor

Juan Carvajal

---


