import threading
import urllib.request

URL = "http://localhost:8081/health"

def fazer_requisicao(id_req):
    try:
        with urllib.request.urlopen(URL) as resp:
            status = resp.status
            headers = dict(resp.headers)
            payload = resp.read().decode()
            print(f"[Req {id_req}] Status: {status}")
            print(f"[Req {id_req}] Headers: {headers}")
            print(f"[Req {id_req}] Payload: {payload}\n")
    except Exception as e:
        print(f"[Req {id_req}] Erro: {e}")

threads = []
for i in range(1, 11):
    t = threading.Thread(target=fazer_requisicao, args=(i,))
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()

print("Todas as 10 requisicoes concluidas.")
