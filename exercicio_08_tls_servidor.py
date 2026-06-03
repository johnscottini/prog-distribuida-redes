import ssl
import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", 8443))
servidor.listen(5)

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain("server.crt", "server.key")

print("Servidor TLS aguardando na porta 8443")

while True:
    conn, addr = servidor.accept()
    try:
        tls_conn = contexto.wrap_socket(conn, server_side=True)
        tls_conn.recv(4096)
        corpo = "Resposta via TLS local"
        corpo_bytes = corpo.encode()
        resposta = (
            f"HTTP/1.1 200 OK\r\n"
            f"Content-Type: text/plain\r\n"
            f"Content-Length: {len(corpo_bytes)}\r\n"
            f"Connection: close\r\n"
            f"\r\n"
        ).encode() + corpo_bytes
        tls_conn.sendall(resposta)
        tls_conn.close()
    except ssl.SSLError as e:
        print(f"Erro SSL: {e}")
        conn.close()
