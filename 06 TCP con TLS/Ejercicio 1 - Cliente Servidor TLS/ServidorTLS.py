import socket
import ssl

HOST = "192.168.20.3"  # IP del servidor
PUERTO = 5000

# Configurar TLS
contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain(
    certfile="certificado.pem",
    keyfile="private.pem"
)

# Crear socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST, PUERTO))
servidor.listen(1)

print(f"Servidor TLS escuchando en {HOST}:{PUERTO}")

conexion, direccion = servidor.accept()

try:
    with contexto.wrap_socket(conexion, server_side=True) as cliente:
        print("Conexión TLS establecida")
        print("Cliente conectado:", direccion)

        mensaje = cliente.recv(1024).decode("utf-8")
        print("Mensaje recibido:", mensaje)

        cliente.sendall(b"Mensaje recibido correctamente")
finally:
    servidor.close()

print("Conexión finalizada")