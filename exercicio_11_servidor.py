import socket

PORTA = 50000

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", PORTA))
servidor.listen(1)
print(f"Servidor de arquivos aguardando na porta {PORTA}")

conn, addr = servidor.accept()
print(f"Conexao de {addr}")

nome_bytes = b""
while len(nome_bytes) < 256:
    chunk = conn.recv(256 - len(nome_bytes))
    if not chunk:
        break
    nome_bytes += chunk
nome_arquivo = nome_bytes.decode().strip()

tamanho_bytes = b""
while len(tamanho_bytes) < 16:
    chunk = conn.recv(16 - len(tamanho_bytes))
    if not chunk:
        break
    tamanho_bytes += chunk
tamanho = int(tamanho_bytes.decode().strip())

conteudo = b""
while len(conteudo) < tamanho:
    chunk = conn.recv(min(4096, tamanho - len(conteudo)))
    if not chunk:
        break
    conteudo += chunk

print(f"Nome: {nome_arquivo}")
print(f"Tamanho: {tamanho} bytes")
print(f"Conteudo:\n{conteudo.decode()}")

novo_nome = "recebido_" + nome_arquivo
with open(novo_nome, "wb") as f:
    f.write(conteudo)
print(f"Arquivo salvo como: {novo_nome}")

conn.close()
servidor.close()
