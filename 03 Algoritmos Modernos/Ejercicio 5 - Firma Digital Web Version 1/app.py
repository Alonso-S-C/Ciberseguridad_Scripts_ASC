from flask import Flask, render_template, request
import rsa
import hashlib
import os


class FirmaDocumentos:

    def __init__(self):
        self.archivo_firma = "firma_documento.bin"

    def llave_publica(self):
        with open("public_key1.pem", "rb") as file:
            public_key = rsa.PublicKey.load_pkcs1(file.read())
            return public_key

    def llave_privada(self):
        with open("private_key1.pem", "rb") as file:
            private_key = rsa.PrivateKey.load_pkcs1(file.read())
            return private_key

    def hash_documento(self, documento_path):
        sha = hashlib.sha256()

        with open(documento_path, "rb") as file:
            for bloques in iter(lambda: file.read(2048), b""):
                sha.update(bloques)

        return sha.digest()

    def firma_documento(self, documento_path):
        llave_privada = self.llave_privada()

        hash_doc = self.hash_documento(documento_path)

        firma = rsa.sign(
            hash_doc,
            llave_privada,
            'SHA-256'
        )

        with open(self.archivo_firma, "wb") as f:
            f.write(firma)

        return "Documento firmado correctamente."

    def verificar_firma(self, documento_path):
        llave_publica = self.llave_publica()

        hash_doc = self.hash_documento(documento_path)

        try:
            with open(self.archivo_firma, "rb") as file:
                firma = file.read()

            rsa.verify(
                hash_doc,
                firma,
                llave_publica
            )

            return "Documento válido. El documento no ha sido alterado."

        except rsa.VerificationError:
            return "Documento alterado. La firma no es válida."

        except FileNotFoundError:
            return "No existe una firma. Primero debes firmar el documento."

        except Exception as e:
            return "Error al verificar: " + str(e)


app = Flask(__name__)

sistema = FirmaDocumentos()


@app.route("/", methods=["GET", "POST"])
def inicio():

    mensaje = ""
    tipo = ""

    if request.method == "POST":

        archivo = request.files.get("archivo")
        nombre_archivo = request.form.get("nombre_archivo")

        ruta_documento = ""

        if archivo and archivo.filename != "":
            os.makedirs("documentos", exist_ok=True)

            ruta_documento = os.path.join(
                "documentos",
                archivo.filename
            )

            archivo.save(ruta_documento)

        elif nombre_archivo:
            ruta_documento = os.path.join(
                "documentos",
                nombre_archivo
            )

        if not ruta_documento:
            mensaje = "Selecciona o escribe un documento."
            tipo = "error"

        elif not os.path.exists(ruta_documento):
            mensaje = "El documento no existe."
            tipo = "error"

        else:

            accion = request.form.get("accion")

            if accion == "firmar":

                try:
                    mensaje = sistema.firma_documento(
                        ruta_documento
                    )
                    tipo = "correcto"

                except Exception as e:
                    mensaje = "Error al firmar: " + str(e)
                    tipo = "error"

            elif accion == "verificar":

                mensaje = sistema.verificar_firma(
                    ruta_documento
                )

                if "válido" in mensaje:
                    tipo = "correcto"
                else:
                    tipo = "error"

    return render_template(
        "index.html",
        mensaje=mensaje,
        tipo=tipo
    )


@app.route("/salir")
def salir():

    return """
    <h2>Aplicación finalizada</h2>
    <p>Ya puedes cerrar esta ventana y detener el servidor desde la terminal.</p>
    """


if __name__ == "__main__":
    app.run(debug=True)