import rsa
public_key, private_key = rsa.newkeys(2048)
with open("public_key1.pem", "wb") as f:
    f.write(public_key.save_pkcs1(format='PEM'))
with open("private_key1.pem", "wb") as f:
    f.write(private_key.save_pkcs1(format='PEM'))