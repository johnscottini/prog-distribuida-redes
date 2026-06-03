import socket

configs = [
    (socket.AF_INET,  socket.SOCK_STREAM, "127.0.0.1"),
    (socket.AF_INET,  socket.SOCK_DGRAM,  "127.0.0.1"),
    (socket.AF_INET6, socket.SOCK_STREAM, "::1"),
    (socket.AF_INET6, socket.SOCK_DGRAM,  "::1"),
]

nomes_familia = {socket.AF_INET: "AF_INET", socket.AF_INET6: "AF_INET6"}
nomes_tipo    = {socket.SOCK_STREAM: "SOCK_STREAM", socket.SOCK_DGRAM: "SOCK_DGRAM"}

PORT = 12345

for familia, tipo, host in configs:
    label = f"{nomes_familia[familia]} + {nomes_tipo[tipo]}"
    s = None
    try:
        s = socket.socket(familia, tipo)
        s.bind((host, PORT))
        print(f"[OK]   {label} -> bind em {host}:{PORT}")
    except OSError as e:
        print(f"[ERRO] {label} -> {e}")
    finally:
        if s:
            s.close()
