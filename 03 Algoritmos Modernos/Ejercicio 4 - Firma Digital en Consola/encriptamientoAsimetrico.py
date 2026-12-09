import rsa
import hashlib


def llave_publica():
    with open("public_key1.pem", "rb") as file:
        public_key = rsa.PublicKey.load_pkcs1(file.read())
        return public_key

def llave_privada():
    with open("private_key1.pem", "rb") as file:
        private_key = rsa.PrivateKey.load_pkcs1(file.read())
        return private_key

# Obteniendo hash de documentos
def hash_documento(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for blokes in iter(lambda: file.read(2048), b""):
            sha.update(blokes)
    return sha.digest()

def firma_documento(documento_path, llave_privada):
    hash_doc = hash_documento(documento_path)
    # Se firma con la llave PRIVADA
    firma = rsa.sign(hash_doc, llave_privada, 'SHA-256')
    with open("firma_documento.bin", "wb") as f:
        f.write(firma)
    print("Documento firmado")

def verificar_firma(documento_path, llave_publica):
    hash_doc = hash_documento(documento_path)
    try:
        with open("firma_documento.bin", "rb") as file:
            firma = file.read()
            rsa.verify(hash_doc, firma, llave_publica)
            print("La firma es valida. El documento no ha sido alterado.")
    except rsa.VerificationError:
        print("La firma no es valida. El documento ha sido alterado.")
    except Exception as e:
        print(f"Error al verificar la firma: {e}")


if __name__ == "__main__":
    documento_path = "planet.png"
    llave_publica = llave_publica()
    llave_privada = llave_privada()

    while True:
        print("\n===== MENÚ =====")
        print("1. Firmar documento")
        print("2. Verificar documento")
        print("3. Salir")
        
        opcion = input("Elige una opción: ")

        if opcion == "1":
            firma_documento(documento_path, llave_privada)
        elif opcion == "2":
            verificar_firma(documento_path, llave_publica)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
