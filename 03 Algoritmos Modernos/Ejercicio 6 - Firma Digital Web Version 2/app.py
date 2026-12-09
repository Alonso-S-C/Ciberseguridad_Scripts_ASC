import rsa
import hashlib
import os
import threading
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename


class FirmaDocumentos:
    """Clase con la lógica de firma y verificación (tu código original)."""

    def __init__(self):
        self.llave_publica = self.cargar_llave_publica()
        self.llave_privada = self.cargar_llave_privada()

    def cargar_llave_publica(self):
        with open("public_key1.pem", "rb") as file:
            return rsa.PublicKey.load_pkcs1(file.read())

    def cargar_llave_privada(self):
        with open("private_key1.pem", "rb") as file:
            return rsa.PrivateKey.load_pkcs1(file.read())

    # Obtiene el hash del documento (recibe el archivo subido)
    def hash_documento(self, archivo):
        sha = hashlib.sha256()
        for blokes in iter(lambda: archivo.read(2048), b""):
            sha.update(blokes)
        return sha.digest()

    # Cada documento tiene su propia firma: firmas/<nombre del archivo>.firma
    def ruta_firma(self, nombre):
        os.makedirs("firmas", exist_ok=True)
        return os.path.join("firmas", secure_filename(nombre) + ".firma")

    def tiene_firma(self, nombre):
        return os.path.exists(self.ruta_firma(nombre))

    def firmar(self, archivo):
        hash_doc = self.hash_documento(archivo)
        # Se firma con la llave PRIVADA
        firma = rsa.sign(hash_doc, self.llave_privada, "SHA-256")
        with open(self.ruta_firma(archivo.filename), "wb") as f:
            f.write(firma)

    def verificar(self, archivo):
        hash_doc = self.hash_documento(archivo)
        with open(self.ruta_firma(archivo.filename), "rb") as f:
            firma = f.read()
        # Si no coincide, rsa.verify lanza rsa.VerificationError
        rsa.verify(hash_doc, firma, self.llave_publica)


app = Flask(__name__)
firmador = FirmaDocumentos()


@app.route("/")
def inicio():
    return render_template("index.html", mensaje="", clase="", nombre="")


@app.route("/firmar", methods=["POST"])
def firmar():
    archivo = request.files.get("archivo")
    if archivo is None or archivo.filename == "":
        return render_template("index.html", mensaje="Selecciona un archivo", clase="error", nombre="")

    firmador.firmar(archivo)
    return render_template("index.html", mensaje="Documento firmado", clase="ok", nombre=archivo.filename)


@app.route("/verificar", methods=["POST"])
def verificar():
    archivo = request.files.get("archivo")
    if archivo is None or archivo.filename == "":
        return render_template("index.html", mensaje="Selecciona un archivo", clase="error", nombre="")

    if not firmador.tiene_firma(archivo.filename):
        return render_template("index.html", mensaje="Documento no válido: no tiene firma", clase="error", nombre=archivo.filename)

    try:
        firmador.verificar(archivo)
        mensaje = "Documento válido"
        clase = "ok"
    except rsa.VerificationError:
        mensaje = "Firma no válida: documento alterado"
        clase = "error"

    return render_template("index.html", mensaje=mensaje, clase=clase, nombre=archivo.filename)


@app.route("/salir")
def salir():
    # Cierra el servidor medio segundo después de mostrar el mensaje
    threading.Timer(0.5, lambda: os._exit(0)).start()
    return "<h2 style='font-family:Arial;text-align:center;margin-top:100px'>Saliendo... Ya puedes cerrar esta pestaña.</h2>"


if __name__ == "__main__":
    app.run(debug=False)
