import socket
import os

ARQUIVO = "arquivo_envio.txt"
SERVIDOR = ("127.0.0.1", 50000)

with open(ARQUIVO, "rb") as f:
    conteudo = f.read()

nome = os.path.basename(ARQUIVO)
tamanho = len(conteudo)

print(f"Nome: {nome}")
print(f"Tamanho: {tamanho} bytes")
print(f"Conteudo:\n{conteudo.decode()}")

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(SERVIDOR)

cliente.send(nome.ljust(256).encode())
cliente.send(str(tamanho).ljust(16).encode())
cliente.send(conteudo)

cliente.close()
print("Arquivo enviado com sucesso.")
