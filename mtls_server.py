import http.server
import ssl
from pprint import pformat

HOST = "127.0.0.1"
PORT = 4443

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        # TLS already validated the client certificate chain (because CERT_REQUIRED).
        peer_cert = self.connection.getpeercert()

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()

        body = [
            "Hello from mTLS Server A!",
            "",
            "Client certificate (as seen by server):",
            pformat(peer_cert),
            "",
            f"Request path: {self.path}",
        ]
        self.wfile.write(("\n".join(body) + "\n").encode("utf-8"))

    def log_message(self, fmt, *args):
        print("%s - - [%s] %s" % (self.client_address[0], self.log_date_time_string(), fmt % args))

def main():
    httpd = http.server.HTTPServer((HOST, PORT), Handler)

    ctx = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ctx.load_cert_chain(certfile="certs/server.crt", keyfile="certs/server.key")

    # Trust this CA for verifying client certificates
    ctx.load_verify_locations(cafile="certs/ca.crt")

    # Require the client to present a certificate
    ctx.verify_mode = ssl.CERT_REQUIRED

    # Optional hardening
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2

    httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    print(f"mTLS Server A listening on https://{HOST}:{PORT}")
    httpd.serve_forever()

if __name__ == "__main__":
    main()
