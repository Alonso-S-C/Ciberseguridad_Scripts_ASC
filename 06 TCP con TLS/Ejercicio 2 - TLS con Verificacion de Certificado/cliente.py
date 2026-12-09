import socket
import ssl

HOST = '192.168.20.3'
PORT = 4001

contexto = ssl.create_default_context(
    ssl.Purpose.SERVER_AUTH,
    cafile='certificado_servidor.pem'
)

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
        conexion,
        server_hostname='seguridad.com'
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            mensaje = "Conexion segura\n"
            cliente.sendall(mensaje.encode("utf-8"))
            print("Mensaje enviado al servidor TLS")
except Exception as e:
    print(f"Error al conectar con el servidor TLS: {e}")