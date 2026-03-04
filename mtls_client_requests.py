import requests

URL = "https://127.0.0.1:4443/hello"

# Present client identity (mTLS)
CLIENT_CERT = ("certs/client.crt", "certs/client.key")

# Trust the demo CA (NOT system roots)
CA_CERT = "certs/ca.crt"

def main():
    r = requests.get(URL, cert=CLIENT_CERT, verify=CA_CERT, timeout=5)
    print("Status:", r.status_code)
    print(r.text)

if __name__ == "__main__":
    main()
