# Python mTLS Demo (local)

This demo shows how to:

1. Create a local Certificate Authority (CA)
2. Issue **server** and **client** certificates
3. Run an HTTPS server that **requires** client certificates (mTLS)
4. Call that server using a Python mTLS client
5. (Optional) Run a second server and make a server-to-server mTLS call

## Prereqs

- Python 3.10+ (3.12+ fine)
- OpenSSL CLI available in your terminal
  - macOS: `brew install openssl` (or use Apple OpenSSL if present)
  - Ubuntu/Debian: `sudo apt-get install openssl`
  - Windows: install OpenSSL (e.g., via Git for Windows, Chocolatey, or Win64 OpenSSL)

## Files

- `generate_certs.sh` / `generate_certs.ps1` – generate CA, server cert, client cert
- `certs/server.cnf`, `certs/client.cnf` – OpenSSL configs (SAN for localhost included)
- `mtls_server.py` – HTTPS server requiring client certs
- `mtls_server_b.py` – (optional) second HTTPS server requiring client certs
- `mtls_client_requests.py` – mTLS client using `requests`
- `mtls_client_stdlib.py` – mTLS client using Python stdlib only
- `server_calls_server.py` – “server → server” mTLS call example

## 1) Generate certificates

### macOS / Linux (bash)

From the project root:

```bash
chmod +x generate_certs.sh
./generate_certs.sh
```

### Windows (PowerShell)

From the project root:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./generate_certs.ps1
```

After running, you should have (in `certs/`):

- `ca.crt`, `ca.key`
- `server.crt`, `server.key`
- `client.crt`, `client.key`

## 2) Run Server A (mTLS server)

In terminal 1:

```bash
python mtls_server.py
```

Server A listens on: `https://127.0.0.1:4443`

## 3) Call Server A with mTLS

### Using `requests`

Install:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python mtls_client_requests.py
```

### Using stdlib only

Run:

```bash
python mtls_client_stdlib.py
```

If you remove the client cert/key from the client scripts, the TLS handshake should fail (as expected), because the server requires a client certificate.

## 4) Optional: Run Server B and do Server→Server mTLS

In terminal 2:

```bash
python mtls_server_b.py
```

Server B listens on: `https://127.0.0.1:4444`

Now in terminal 3:

```bash
python server_calls_server.py
```

That script makes an mTLS call to Server B using the client certificate as its identity (for a more realistic setup, mint a distinct “serverA-as-client” certificate).

## Troubleshooting

- **Hostname verification errors**: this demo includes SANs for `localhost` and `127.0.0.1`. Regenerate certs if you changed hostnames.
- **Handshake failures**: verify the client is sending `client.crt` + `client.key` and the server is set to `CERT_REQUIRED`.
- **Wrong CA**: the client must trust `certs/ca.crt` (not system roots).
- **Port already in use**: change ports in the scripts if 4443/4444 are taken.

## Security notes (demo vs real life)

This is a teaching demo:
- Protect private keys (file permissions, HSM/KMS, rotation)
- Use per-service identities and short-lived certs
- Consider revocation (CRL/OCSP), policy OIDs, and authorization checks on cert fields
- Prefer TLS 1.3 where possible
