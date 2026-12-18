
# HTTP Traffic Analysis Using Wireshark

## Overview

This lab demonstrates how HTTP/1.1 requests and responses are transmitted over TCP using Python sockets. Wireshark is used to inspect plaintext HTTP messages, TCP sequence numbers, acknowledgments, and packet structure.

## How to Run

Start Wireshark on the Loopback (`lo`) interface and apply the display filter `tcp.port == 8001`.

Run the server and client in separate terminals:

```bash
python3 http_server.py
```

```bash
python3 http_client.py
```

## 1. HTTP Request — Client → Server

```http
GET /Hello HTTP/1.1
Host: 127.0.0.1:8001
User-Agent: Python-Client
Accept: */*
Connection: close

```

The client requests `/Hello`. The request contains 104 bytes, including the request line, headers and CRLF delimiters. The HTTP body is empty.

![HTTP request packet structure](./images/http-request.png)

## 2. HTTP Response — Server → Client

```http
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 11
Connection: close

Hello World
```

The server returns a successful response containing an 11-byte body. The complete HTTP response occupies 95 TCP payload bytes: 84 bytes for the status line, headers and delimiters, and 11 bytes for the body.

![HTTP response packet structure](./images/http-response.png)

## 3. Wireshark Capture

![Actual Wireshark capture](./images/http-wireshark.png)

Both endpoints use `127.0.0.1`. The observed client port is 37238 and the server port is 8001.

| Packet | Direction | Description | Seq | Ack | TCP Len |
|---|---|---|---:|---:|---:|
| 1 | Client → Server | SYN | 0 | — | 0 |
| 2 | Server → Client | SYN, ACK | 0 | 1 | 0 |
| 3 | Client → Server | ACK | 1 | 1 | 0 |
| 4 | Client → Server | HTTP GET | 1 | 1 | 104 |
| 5 | Server → Client | ACK | 1 | 105 | 0 |
| 6 | Server → Client | HTTP 200 OK | 1 | 105 | 95 |
| 7 | Client → Server | ACK | 105 | 96 | 0 |
| 8 | Server → Client | FIN, ACK | 96 | 105 | 0 |
| 9 | Client → Server | FIN, ACK | 105 | 97 | 0 |
| 10 | Server → Client | ACK | 97 | 106 | 0 |

Sequence numbers are relative. TCP values for packets 4 and 6 are inferred from the surrounding acknowledgments.

## 4. HTTP Communication Diagram

![HTTP communication sequence](./images/http-diagram.png)

- Packets 1–3: TCP three-way handshake.
- Packets 4–7: HTTP request, response and acknowledgments.
- Packets 8–10: TCP connection termination.

The server acknowledges the request with `Ack = 1 + 104 = 105`.
The client acknowledges the response with `Ack = 1 + 95 = 96`.

## 5. Frame Length vs. TCP Payload

| Component | Request (Packet 4) | Response (Packet 6) |
|---|---:|---:|
| Link-layer header | 14 | 14 |
| IPv4 header | 20 | 20 |
| TCP header (with options) | 32 | 32 |
| TCP payload | 104 | 95 |
| Total frame length | 170 | 161 |

All sizes are in bytes. The individual header sizes are inferred and can be confirmed in the packet details. TCP counts HTTP headers and body as payload, but not the TCP or IP headers.

## 6. Packet Capture File

[Download the Wireshark capture](./http-capture.pcapng)

Open the capture in Wireshark and select **Follow → TCP Stream** on packet 4 to inspect the complete plaintext HTTP conversation.

## Conclusion

The experiment demonstrates that HTTP sends requests, headers and response bodies without encryption. A total of 199 TCP payload bytes were exchanged across 10 packets. HTTPS will be explored separately to compare encrypted communication with this plaintext baseline.

This is a simplified local educational lab, not a production HTTP server.
