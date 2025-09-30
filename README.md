# Criptografía Asimétrica en Python  

Caso práctico – Juan Perea  

Este repositorio contiene un ejemplo práctico de **cifrado y descifrado con criptografía asimétrica (RSA)** en Python.  
Fue realizado como caso práctico por **Juan Perea**.

---

## Descripción
La criptografía asimétrica utiliza un **par de claves**:
- Una **clave pública** para cifrar los mensajes.
- Una **clave privada** para descifrarlos.

Este ejemplo muestra cómo:
1. Generar un par de claves RSA.
2. Cifrar un mensaje con la clave pública.
3. Descifrar el mensaje con la clave privada.

---

## Requisitos
Para ejecutar este proyecto necesitas tener instalado en tu equipo:

- [Python 3](https://www.python.org/downloads/)  
- Librería **cryptography** (puedes instalarla con el siguiente comando):

```bash
pip install cryptography

git clone https://github.com/tu-usuario/criptografia-asimetrica-python.git

cd criptografia-asimetrica-python

python criptografia_asimetrica.py

