import socket

HOST = "0.0.0.0"
PORT = 12346

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((HOST, PORT))
print(f"Servidor UDP ativo em {HOST}:{PORT}")

while True:
    dados, endereco = servidor.recvfrom(4096)
    ip_origem, porta_origem = endereco
    tamanho_payload = len(dados)
    print(f"De {ip_origem}:{porta_origem} | Tamanho: {tamanho_payload} bytes")
    print(f"Mensagem: {dados.decode()}\n")
    servidor.sendto(dados, endereco)
