import socket
import multiprocessing

def handle_client(conn, addr):
    ip, porta = addr
    try:
        while True:
            dados = conn.recv(1024)
            if not dados:
                break
            print(f"IP: {ip} | Porta: {porta} | Mensagem: {dados.decode()}")
            conn.sendall(dados)
    finally:
        conn.close()

def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind(("0.0.0.0", 12347))
    servidor.listen(10)
    print("Servidor TCP aguardando em 0.0.0.0:12347")

    while True:
        conn, addr = servidor.accept()
        processo = multiprocessing.Process(target=handle_client, args=(conn, addr))
        processo.start()
        conn.close()

if __name__ == "__main__":
    main()
