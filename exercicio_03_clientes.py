import socket
import multiprocessing

SERVIDOR = ("127.0.0.1", 12347)

def executar_cliente(id_cliente):
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(SERVIDOR)

    ip, porta = cliente.getsockname()
    print(f"[Cliente {id_cliente}] IP local: {ip} | Porta local: {porta}")

    mensagem = f"Mensagem do cliente {id_cliente}"
    cliente.sendall(mensagem.encode())

    resposta = cliente.recv(1024)
    print(f"[Cliente {id_cliente}] Resposta: {resposta.decode()}")

    cliente.close()

if __name__ == "__main__":
    processos = []
    for i in range(1, 6):
        p = multiprocessing.Process(target=executar_cliente, args=(i,))
        processos.append(p)

    for p in processos:
        p.start()

    for p in processos:
        p.join()
