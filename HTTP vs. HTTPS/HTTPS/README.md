# HTTPS Traffic Analysis with Wireshark

## 1. Overview

This lab demonstrates how HTTPS uses Transport Layer Security (TLS) to protect HTTP communication over TCP. A local Python client and server exchange the same HTTP messages used in the HTTP lab, allowing a direct comparison of plaintext and encrypted network traffic.

## 2. Requirements and setup

- Python 3
- OpenSSL
- Wireshark

Generate the local self-signed certificate and private key:

```bash
bash generate_cert.sh
```

Start Wireshark on the loopback interface (`lo`) and apply the display filter:

```text
tcp.port == 8443
```

Run the server in terminal 1:

```bash
python3 https_server.py
```

Run the client in terminal 2:

```bash
python3 https_client.py
```

The client trusts the locally generated certificate. Keep `key.pem` private and do not commit it to GitHub.

## 3. HTTP request and response

The application generates the following request before TLS encryption:

```http
GET /Hello HTTP/1.1
Host: 127.0.0.1:8443
User-Agent: Python-Client
Accept: */*
Connection: close

```

The server generates the following response:

```http
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 11
Connection: close

Hello World
```

TLS encrypts these messages before transmission and decrypts them at the receiving endpoint.

## 4. Experimental results and TLS configuration

### Server output

```text
HTTPS server is running on port 8443
TLS Version: TLSv1.3
Cipher: ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)
HTTP Request:
GET /Hello HTTP/1.1
Host: 127.0.0.1:8443
User-Agent: Python-Client
Accept: */*
Connection: close
```

### Client output

```text
TLS Version: TLSv1.3
Cipher: ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)
HTTP Response:
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 11
Connection: close

Hello World
```

Both endpoints negotiated the same TLS version and cipher suite, and the client successfully received the HTTP response.

### Negotiated TLS configuration

| Parameter | Value |
|---|---|
| TLS version | TLS 1.3 |
| Cipher suite | TLS_AES_256_GCM_SHA384 |
| Symmetric encryption | AES-256 |
| Encryption mode | GCM |
| Symmetric key size | 256 bits |
| Hash function | SHA-384 |
| Server certificate (lab setup) | Self-signed RSA-2048 |

AES-256-GCM provides confidentiality and integrity. SHA-384 is used in TLS key derivation and handshake transcript calculations. The RSA certificate supports server authentication; RSA does not encrypt the HTTP payload in TLS 1.3. The cipher suite output alone does not identify the negotiated key exchange group.

### How HTTPS protects HTTP messages

```text
Client application (plaintext HTTP)
              |
              v
TLS encryption (AES-256-GCM)
              |
              v
TCP/IP (encrypted TLS records captured by Wireshark)
              |
              v
TLS decryption at the server
              |
              v
Server application (plaintext HTTP)
```

The response follows the same process in the opposite direction. The application can read its messages, but the captured HTTP content is encrypted.

## 5. Wireshark capture

![HTTPS Wireshark capture](./images/https-wireshark.png)

| Component | Value |
|---|---|
| Client IP | 127.0.0.1 |
| Client port | 52894 |
| Server IP | 127.0.0.1 |
| Server port | 8443 |
| Transport protocol | TCP |
| Security protocol | TLS 1.3 |
| Captured packets | 15 |

| Packets | Description |
|---|---|
| 1–3 | TCP three-way handshake |
| 4 | TLS Client Hello |
| 5 | TCP acknowledgment |
| 6 | Server Hello and additional TLS records |
| 7 | TCP acknowledgment |
| 8 | Change Cipher Spec and encrypted TLS record |
| 9–12 | Encrypted TLS records |
| 13 | TCP acknowledgment |
| 14 | Encrypted TLS record |
| 15 | TCP reset (RST) |

Packet 4 carries 517 bytes of TCP payload: `1 + 517 = 518` (server acknowledgment). Packet 6 carries 1,365 bytes of TCP payload: `1 + 1365 = 1366` (client acknowledgment). These payload sizes are inferred from the captured frame lengths and relative acknowledgment numbers.

## 6. HTTPS communication diagram

![HTTPS communication diagram](./images/https-diagram.png)

The communication consists of TCP connection establishment, TLS negotiation, encrypted HTTP exchange, and connection termination. The diagram is simplified: the exact encrypted HTTP record locations have not been verified. In TLS 1.3, encrypted handshake messages can also appear as Application Data. The Change Cipher Spec records are compatibility messages, not a separate key exchange.

The captured connection ends with a TCP reset rather than a graceful FIN exchange. This is an observed limitation of this run; its precise cause has not been established.

## 7. HTTP vs. HTTPS TCP stream analysis

In Wireshark, right-click a packet from the local connection and select **Follow > TCP Stream**. Select ASCII as the display format.

### HTTP — Plaintext communication

![HTTP plaintext TCP stream](./images/http-tcp-stream.png)

The original HTTP experiment on port 8001 exposes the request method, URL path, headers, response status, and the message `Hello World` directly in the TCP stream.

### HTTPS — Encrypted communication

![HTTPS encrypted TCP stream](./images/https-tcp-stream.png)

The HTTPS stream contains binary TLS records. The HTTP request and response are not directly readable. Red represents client-to-server data, blue represents server-to-client data, and dots represent non-printable bytes. Initial TLS negotiation information is not necessarily encrypted.

### Visual comparison

![Illustrative HTTP versus HTTPS comparison](./images/http-vs-https.png)

| Feature | HTTP | HTTPS |
|---|---|---|
| Server port in this lab | 8001 | 8443 |
| Captured packets | 10 | 15 |
| TCP handshake | Yes | Yes |
| TLS handshake | No | Yes |
| HTTP request and URL path | Plaintext | Encrypted |
| HTTP headers and response body | Plaintext | Encrypted |
| IP addresses and TCP ports | Visible | Visible |
| TCP sequence and acknowledgment numbers | Visible | Visible |

Packet counts are specific to these experiments and may vary in other runs.

## 8. Capture file

[Download the HTTPS Wireshark capture](./https-capture.pcapng)

## 9. Conclusion

The experiment demonstrates the confidentiality provided by TLS 1.3. Unlike HTTP, HTTPS protects the application messages from direct inspection of the captured TCP stream while leaving network and transport headers visible. TLS also provides integrity protection and server authentication when certificate verification is correctly configured.
