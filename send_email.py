import smtplib
import os
from email.message import EmailMessage


def send_email(recipient: str, subject: str, body: str) -> None:
    """
    Envía un correo electrónico mediante la cuenta de Gmail configurada
    en las variables de entorno GMAIL_USER y GMAIL_APP_PASSWORD.

    Args:
        recipient: Dirección de correo del destinatario.
        subject:   Asunto del mensaje.
        body:      Cuerpo del mensaje (texto plano).
    """
    sender = os.environ.get("GMAIL_USER")
    password = os.environ.get("GMAIL_APP_PASSWORD")

    if not sender or not password:
        raise EnvironmentError(
            "Las variables de entorno GMAIL_USER y GMAIL_APP_PASSWORD "
            "deben estar definidas."
        )

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP("smtp.gmail.com", port=587) as smtp:
            smtp.ehlo()                        # Identifica el cliente ante el servidor
            smtp.starttls()                    # Inicia la conexión cifrada (TLS)
            smtp.ehlo()                        # Re-identifica tras elevar a TLS
            smtp.login(sender, password)       # Autenticación con contraseña de app
            smtp.send_message(msg)

        print(f"Correo enviado correctamente a {recipient}.")

    except smtplib.SMTPAuthenticationError:
        print(
            "Error de autenticación: verifica que GMAIL_USER y "
            "GMAIL_APP_PASSWORD sean correctos y que las contraseñas "
            "de aplicación estén habilitadas en tu cuenta de Google."
        )
    except smtplib.SMTPConnectError:
        print(
            "Error de conexión: no se pudo conectar a smtp.gmail.com:587. "
            "Revisa tu conexión a Internet o la configuración del firewall."
        )
    except smtplib.SMTPException as exc:
        print(f"Error SMTP inesperado: {exc}")
    except OSError as exc:
        print(f"Error de red: {exc}")


if __name__ == "__main__":
    # --- Ejemplo de uso ---
    send_email(
        recipient="juanpablogiraldoechavarria@gmail.com",
        subject="Correo de prueba",
        body="Hola, este es un correo de prueba enviado con Python y smtplib.",
    )
