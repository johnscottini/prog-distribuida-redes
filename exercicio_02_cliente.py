import socket
import random
import string

SERVIDOR = ("127.0.0.1", 12346)

cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
cliente.settimeout(2)

for i in range(1, 11):
    tamanho = random.randint(10, 2000)
    conteudo = "".join(random.choices(string.ascii_letters + string.digits, k=tamanho))
    mensagem = f"{i} - {conteudo}"
    cliente.sendto(mensagem.encode(), SERVIDOR)
    print(f"Enviada mensagem {i} com {len(mensagem)} bytes")

cliente.close()
