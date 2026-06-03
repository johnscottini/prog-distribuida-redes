import ssl
import socket

HOST = "www.google.com"
PORTA = 443

contexto = ssl.create_default_context()

with socket.create_connection((HOST, PORTA)) as sock:
    with contexto.wrap_socket(sock, server_hostname=HOST) as tls:
        certificado = tls.getpeercert()

        print("=== Certificado ===")
        print(certificado)

        print("\n=== Issuer ===")
        print(certificado.get("issuer"))

        print("\n=== Validade ===")
        print(f"De:  {certificado.get('notBefore')}")
        print(f"Ate: {certificado.get('notAfter')}")

        print("\n=== Versao TLS ===")
        print(tls.version())

        print("\n=== Cipher negociado ===")
        print(tls.cipher())

        der = tls.getpeercert(binary_form=True)
        pem = ssl.DER_cert_to_PEM_cert(der)
        print("\n=== Certificado em formato PEM ===")
        print(pem)
