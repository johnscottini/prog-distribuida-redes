import socket

HOST = "::1"
PORT = 12349

try:
    cliente = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
    cliente.connect((HOST, PORT, 0, 0))

    ip, porta, _, _ = cliente.getsockname()
    print(f"Cliente IPv6 conectado - IP: {ip} | Porta: {porta}")

    mensagem = "Ola via IPv6!"
    cliente.sendall(mensagem.encode())

    resposta = cliente.recv(1024)
    print(f"Resposta do servidor: {resposta.decode()}")

    cliente.close()
except OSError as e:
    print(f"[ERRO] Falha na conexao IPv6: {e}")
