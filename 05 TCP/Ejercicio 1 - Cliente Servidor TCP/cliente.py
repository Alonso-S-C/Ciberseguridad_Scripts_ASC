import socket
HOST = '192.168.20.3'
PUERTO = 5000

def main():
    mensaje = input("Ingrese un mensaje para enviar al servidor: ")
    with socket.create_connection((HOST, PUERTO),timeout=10) as cliente:
        cliente.sendall(mensaje.encode('utf-8'))
    print(f"Mensaje enviado al servidor: {mensaje}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
