import socket
import ssl

HOST = "192.168.20.3"  # IP del servidor
PUERTO = 5000

# Configuración TLS
contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((HOST, PUERTO)) as sock:

        with contexto.wrap_socket(
            sock,
            server_hostname=HOST
        ) as cliente:

            print("Conexión TLS establecida")

            mensaje = "Hola desde el cliente TLS"
            cliente.sendall(mensaje.encode())

            respuesta = cliente.recv(1024).decode()
            print("Respuesta del servidor:", respuesta)

except Exception as e:
    print("Error:", e)

