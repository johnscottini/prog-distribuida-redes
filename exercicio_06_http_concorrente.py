import socket
import multiprocessing

def processar_requisicao(conn):
    requisicao = conn.recv(4096).decode(errors="ignore")
    linhas = requisicao.split("\r\n")
    linha_req = linhas[0] if linhas else ""
    partes = linha_req.split()
    caminho = partes[1] if len(partes) > 1 else "/"

    if caminho == "/":
        status = "200 OK"
        corpo = "<html><body><h1>RAIZ</h1></body></html>"
    elif caminho == "/health":
        status = "200 OK"
        corpo = "<html><body><h1>HEALTH</h1></body></html>"
    else:
        status = "404 Not Found"
        corpo = "<html><body><h1>Not Found</h1></body></html>"

    corpo_bytes = corpo.encode()
    resposta = (
        f"HTTP/1.1 {status}\r\n"
        f"Content-Type: text/html\r\n"
        f"Content-Length: {len(corpo_bytes)}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    ).encode() + corpo_bytes

    conn.sendall(resposta)
    conn.close()

def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind(("0.0.0.0", 8081))
    servidor.listen(20)
    print("Servidor HTTP concorrente na porta 8081")

    while True:
        conn, addr = servidor.accept()
        p = multiprocessing.Process(target=processar_requisicao, args=(conn,))
        p.start()
        conn.close()

if __name__ == "__main__":
    main()
