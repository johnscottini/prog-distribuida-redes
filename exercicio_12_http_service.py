import socket
from datetime import datetime

def processar_requisicao(conn, addr):
    try:
        dados = conn.recv(4096).decode(errors="ignore")
        linhas = dados.split("\r\n")
        linha_req = linhas[0] if linhas else ""
        partes = linha_req.split()
        metodo = partes[0] if len(partes) > 0 else ""
        caminho = partes[1] if len(partes) > 1 else "/"

        horario = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{horario}] {metodo} {caminho} de {addr[0]}:{addr[1]}")

        if caminho == "/":
            status = "200 OK"
            corpo = "OK"
        elif caminho == "/admin":
            status = "403 Forbidden"
            corpo = "Forbidden"
        else:
            status = "404 Not Found"
            corpo = "Not Found"

        corpo_bytes = corpo.encode()
        resposta = (
            f"HTTP/1.1 {status}\r\n"
            f"Content-Type: text/plain\r\n"
            f"Content-Length: {len(corpo_bytes)}\r\n"
            f"Connection: close\r\n"
            f"\r\n"
        ).encode() + corpo_bytes

        conn.sendall(resposta)
    finally:
        conn.close()

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", 8082))
servidor.listen(10)
print("Servidor HTTP na porta 8082")

while True:
    conn, addr = servidor.accept()
    processar_requisicao(conn, addr)
