import socket
import time

HOST = "127.0.0.1"
PORTA_INICIO = 1
PORTA_FIM = 1024
TIMEOUT = 0.1

portas_abertas = []
inicio_total = time.time()

print(f"Iniciando scan de {HOST}:{PORTA_INICIO} ate {PORTA_FIM}...\n")

for porta in range(PORTA_INICIO, PORTA_FIM + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)
    resultado = s.connect_ex((HOST, porta))
    if resultado == 0:
        portas_abertas.append(porta)
        print(f"Porta {porta}: ABERTA")
    s.close()

tempo_total = time.time() - inicio_total

print(f"\nPortas abertas detectadas: {portas_abertas}")
print(f"Tempo total: {tempo_total:.2f}s")
