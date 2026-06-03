import socket

HOST = "::1"
PORT = 12349

try:
    servidor = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT, 0, 0))
    servidor.listen(5)
    print(f"Servidor IPv6 ativo em [{HOST}]:{PORT}")

    conn, addr = servidor.accept()
    print(f"Conexao recebida de {addr}")
    dados = conn.recv(1024)
    print(f"Mensagem: {dados.decode()}")
    conn.sendall(dados)
    conn.close()
    servidor.close()
except OSError as e:
    print(f"[ERRO] IPv6 nao disponivel neste ambiente: {e}")
