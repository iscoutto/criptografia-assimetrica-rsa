from socket import *

import random

import math
 
# ----------- Mesmas funções RSA (copiadas) -----------

def mdc(a, b):

    while b != 0:

        a, b = b, a % b

    return a
 
def modinv(a, m):

    m0, x0, x1 = m, 0, 1

    while a > 1:

        q = a // m

        a, m = m, a % m

        x0, x1 = x1 - q * x0, x0

    return x1 + m0 if x1 < 0 else x1
 
def is_probable_prime(n, k=10):

    if n < 2:

        return False

    for p in [2,3,5,7,11,13,17,19,23,29]:

        if n % p == 0:

            return n == p

    r, s = 0, n-1

    while s % 2 == 0:

        r += 1

        s //= 2

    for _ in range(k):

        a = random.randrange(2, n-1)

        x = pow(a, s, n)

        if x in (1, n-1):

            continue

        for _ in range(r-1):

            x = pow(x, 2, n)

            if x == n-1:

                break

        else:

            return False

    return True
 
def generate_large_prime(bits=2048):

    while True:

        p = random.getrandbits(bits)

        p |= (1 << bits-1) | 1

        if is_probable_prime(p):

            return p
 
def generate_keys(bits=4096):

    p = generate_large_prime(bits//2)

    q = generate_large_prime(bits//2)

    n = p * q

    phi = (p-1)*(q-1)

    e = 65537

    while mdc(e, phi) != 1:

        e = random.randrange(2, phi)

    d = modinv(e, phi)

    return (e, n), (d, n)
 
def rsa_encrypt(msg: str, key):

    e, n = key

    m = int.from_bytes(msg.encode("utf-8"), "big")

    c = pow(m, e, n)

    return str(c).encode("utf-8")
 
def rsa_decrypt(ciphertext: bytes, key):

    d, n = key

    c = int(ciphertext.decode("utf-8"))

    m = pow(c, d, n)

    msg = m.to_bytes((m.bit_length()+7)//8, "big").decode("utf-8")

    return msg
 
# ----------------- Client -----------------

serverName = "10.1.70.37"  # coloque o IP do server

serverPort = 1300

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverName, serverPort))
 
# Gera chaves do cliente

public_key, private_key = generate_keys()
 
# Recebe chave pública do servidor

server_pub = clientSocket.recv(65000).decode("utf-8")

e_server, n_server = [int(x) for x in server_pub.split(",")]

server_public_key = (e_server, n_server)
 
# Envia chave pública do cliente

clientSocket.send(f"{public_key[0]},{public_key[1]}".encode("utf-8"))
 
# Entrada do usuário

sentence = input("Digite a mensagem em minúsculo: ")
 
# Criptografa com chave pública do servidor

encrypted_msg = rsa_encrypt(sentence, server_public_key)

clientSocket.send(encrypted_msg)
 
# Recebe resposta criptografada

encrypted_response = clientSocket.recv(65000)

decrypted_response = rsa_decrypt(encrypted_response, private_key)
 
print("Resposta recebida do servidor:", decrypted_response)
 
clientSocket.close()

 