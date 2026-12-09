import socket
import ssl

HOST = '192.168.20.3'
PORT = 4001

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('certificado.pem', 'private.pem')

with socket.socket() as servidor:
    servidor.bind((HOST, PORT))
    servidor.listen()
    print("Esperando conexión segura del cliente TLS")
    conexion, _ = servidor.accept()

    with conexion:
        with contexto.wrap_socket(conexion, server_side=True) as cliente:
            print('Conexión segura', cliente.version())
            with cliente.makefile('rb') as entrada:
                mensaje = entrada.readline().decode('utf-8').removesuffix('\n')
                print("Mensaje del cliente:", mensaje)