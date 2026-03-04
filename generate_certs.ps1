\
$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force -Path "certs" | Out-Null
Set-Location "certs"

Write-Host "[1/6] Generating CA key..."
openssl genrsa -out ca.key 4096

Write-Host "[2/6] Generating CA certificate..."
openssl req -x509 -new -nodes -key ca.key -sha256 -days 3650 `
  -subj "/C=US/ST=PA/L=Langhorne/O=Demo CA/OU=Security/CN=Demo Root CA" `
  -out ca.crt

Write-Host "[3/6] Generating server key..."
openssl genrsa -out server.key 2048

Write-Host "[4/6] Generating server CSR..."
openssl req -new -key server.key -out server.csr -config server.cnf

Write-Host "[5/6] Signing server certificate with CA (includes SAN)..."
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial `
  -out server.crt -days 825 -sha256 -extensions req_ext -extfile server.cnf

Write-Host "[6/6] Generating client key + CSR + certificate..."
openssl genrsa -out client.key 2048
openssl req -new -key client.key -out client.csr -config client.cnf
openssl x509 -req -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial `
  -out client.crt -days 825 -sha256

Write-Host ""
Write-Host "Done. Generated certs:"
Get-ChildItem ca.crt,ca.key,server.crt,server.key,client.crt,client.key | Select-Object Name,Length
