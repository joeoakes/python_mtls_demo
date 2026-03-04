import http.server
import ssl
from pprint import pformat

HOST = "127.0.0.1"
PORT = 4444

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        peer_cert = self.connection.getpeercert()

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()

        body = [
            "Hello from mTLS Server B!",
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
    ctx.load_verify_locations(cafile="certs/ca.crt")
    ctx.verify_mode = ssl.CERT_REQUIRED
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2

    httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    print(f"mTLS Server B listening on https://{HOST}:{PORT}")
    httpd.serve_forever()

if __name__ == "__main__":
    main()
