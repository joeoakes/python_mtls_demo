import ssl
import http.client

HOST = "127.0.0.1"
PORT = 4443
PATH = "/hello"

def main():
    ctx = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile="certs/ca.crt")
    ctx.load_cert_chain(certfile="certs/client.crt", keyfile="certs/client.key")
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2

    conn = http.client.HTTPSConnection(HOST, PORT, context=ctx, timeout=5)
    conn.request("GET", PATH)
    resp = conn.getresponse()
    print("Status:", resp.status)
    print(resp.read().decode("utf-8"))
    conn.close()

if __name__ == "__main__":
    main()
