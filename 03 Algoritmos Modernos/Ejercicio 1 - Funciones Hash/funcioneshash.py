import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original:", texto)
print("Hash SHA1:", hash_fijo)
hash_fijo2= hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256:", hash_fijo2)

with open("gato.jpg", "rb") as file:
    gato = file.read()
    hash_gato = hashlib.sha256(gato).hexdigest()
    file.close()
print("Hash SHA256:", hash_gato)