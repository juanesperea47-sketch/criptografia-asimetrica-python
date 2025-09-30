# criptografia_asimetrica.py
# Caso práctico de criptografía asimétrica con RSA
# Autor: Juan Perea

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# 1. Generar claves (pública y privada)
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
public_key = private_key.public_key()

# 2. Mensaje original
mensaje = b"Este es un mensaje secreto protegido con RSA."

# 3. Cifrar el mensaje usando la clave pública
mensaje_cifrado = public_key.encrypt(
    mensaje,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Mensaje cifrado:", mensaje_cifrado)

# 4. Descifrar el mensaje usando la clave privada
mensaje_descifrado = private_key.decrypt(
    mensaje_cifrado,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Mensaje descifrado:", mensaje_descifrado.decode())
