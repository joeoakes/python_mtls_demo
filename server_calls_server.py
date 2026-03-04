import ssl
import http.client

# Server B endpoint
HOST = "127.0.0.1"
PORT = 4444
PATH = "/from-server-a"

def call_server_b():
    # Trust the demo CA for verifying Server B
    ctx = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile="certs/ca.crt")

    # Present a client cert to Server B (mTLS).
    # For a more realistic setup, mint a distinct cert for "server-a-as-client".
    ctx.load_cert_chain(certfile="certs/client.crt", keyfile="certs/client.key")
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2

    conn = http.client.HTTPSConnection(HOST, PORT, context=ctx, timeout=5)
    conn.request("GET", PATH)
    resp = conn.getresponse()
    body = resp.read().decode("utf-8")
    conn.close()
    return resp.status, body

def main():
    status, body = call_server_b()
    print("Server B status:", status)
    print(body)

if __name__ == "__main__":
    main()
