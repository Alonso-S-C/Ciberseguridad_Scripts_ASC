import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_aes= os.urandom(32)  # AES-256 key
padding_aes = padding.ANSIX923(128).padder()  # Padding for AES block size (128 bits)
data = "Mensaje a encryptar"  # Data to encrypt
data2 = data.encode("UTF-8")  # Convert data to bytes
Cipher = Cipher(algorithms.AES(key_aes), modes.CBC(os.urandom(16)))  # Create AES cipher in CBC mode with random IV
cifrador = Cipher.encryptor()  # Create encryptor
texto_cifrado = cifrador.update(padding_aes.update(data2) + padding_aes.finali    ze()) + cifrador.finalize()  # Encrypt the padded dat
print("mensaje a encriptar: ", data)
print(texto_cifrado)
descifrador = Cipher.decryptor()  # Create decryptor
unpadder = padding.ANSIX923(128).unpadder()  # Create unpadder for AES block size
texto_descifrado = unpadder.update(descifrador.update(texto_cifrado) + descifrador.finalize()) + unpadder.finalize()  # Decrypt and unpad the data
print("mensaje descifrado: ", texto_descifrado.decode("UTF-8"))