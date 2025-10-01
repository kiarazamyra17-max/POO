from abc import ABC, abstractmethod

# Clase padre Abstracta (Abstracción)
class Notificador(ABC):
    """
    Define una interfaz para enviar notificaciones. 
    Esto nos permite cambiar el método de envío (Email, SMS) fácilmente (Polimorfismo).
    """
    def enviar(self, mensaje):
        # Método abstracto: Todas las clases hijas deben saber 'cómo enviar' un mensaje.
        pass

class NotificadorEmail(Notificador):
    """Envía notificaciones por correo electrónico."""
    def enviar(self, mensaje):
        print(f"[EMAIL] Enviando: '{mensaje}'")

class NotificadorSMS(Notificador):
    """Envía notificaciones por SMS."""
    def enviar(self, mensaje):
        print(f"[SMS] Enviando: '{mensaje}'")

print("\n--- Demostración de Abstracción 2 (Notificador) ---")
email_sender = NotificadorEmail()
sms_sender = NotificadorSMS()

email_sender.enviar("Tu pedido ha sido enviado.")
sms_sender.enviar("Código de verificación: 72396")