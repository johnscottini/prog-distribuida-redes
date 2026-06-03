import socket
import time

ouvinte = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ouvinte.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
ouvinte.bind(("127.0.0.1", 12348))
ouvinte.listen(1)

alvos = [
    ("127.0.0.1", 12348, "Porta aberta (criada no script)"),
    ("127.0.0.1", 19999, "Porta fechada"),
    ("127.0.0.1", 22,    "Porta conhecida do sistema (SSH)"),
]

for host, porta, descricao in alvos:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)

    inicio = time.time()
    resultado = s.connect_ex((host, porta))
    tempo = time.time() - inicio

    estado = "ABERTA" if resultado == 0 else "FECHADA/FILTRADA"
    print(f"{descricao}")
    print(f"  {host}:{porta} | Codigo: {resultado} | Estado: {estado} | Tempo: {tempo:.4f}s\n")

    s.close()

ouvinte.close()
