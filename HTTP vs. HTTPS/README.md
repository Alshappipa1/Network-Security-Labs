

# HTTP vs. HTTPS Traffic Analysis

![HTTP vs HTTPS](./HTTPvsHTTPS.png)

## Overview

This project demonstrates the security differences between HTTP and HTTPS through practical Python implementations and network traffic analysis using Wireshark.

Both experiments use the same HTTP request and response to demonstrate how TLS protects application data during network transmission.

## Labs

### 1. [HTTP Traffic Analysis](./HTTP/)

This lab implements an HTTP client and server using Python TCP sockets.

- TCP three-way handshake.
- HTTP GET request and response.
- TCP sequence and acknowledgment analysis.
- Plaintext communication analysis using Wireshark.
- TCP connection termination.

### 2. [HTTPS Traffic Analysis](./HTTPS/)

This lab extends the HTTP implementation by adding TLS encryption using Python's SSL library.

- Self-signed RSA-2048 certificate generation.
- TCP and TLS handshakes.
- TLS 1.3 communication.
- AES-256-GCM authenticated encryption.
- Encrypted traffic analysis using Wireshark.
- HTTP vs. HTTPS traffic comparison.

## Experimental Results

| Feature | HTTP | HTTPS |
|---|---|---|
| Server Port | 8001 | 8443 |
| Transport Protocol | TCP | TCP |
| Captured Packets | 10 | 15 |
| TCP Handshake | Yes | Yes |
| TLS Handshake | No | Yes |
| Encryption | None | AES-256-GCM |
| HTTP Request | Plaintext | Encrypted |
| HTTP Response | Plaintext | Encrypted |
| Server Authentication | No | Certificate-based |
| Data Confidentiality | No | Yes |
| Data Integrity Protection | No cryptographic protection | Yes |

Packet counts are based on the captured experiments and may vary between runs.

## Tools and Technologies

- Python 3
- TCP Sockets
- Python SSL Library
- OpenSSL
- Wireshark
- Ubuntu Linux

## Repository Structure

```text
HTTPvsHTTPS/
├── HTTP/
├── HTTPS/
├── HTTPvsHTTPS.png
└── README.md
```

Each lab includes its own implementation, documentation,
Wireshark screenshots, and packet capture files.

## Conclusion

The experiments demonstrate how HTTP transmits application
data in plaintext, while HTTPS uses TLS to provide
confidentiality, integrity, and server authentication.

Although HTTPS encrypts HTTP messages, network and transport
information, such as IP addresses, TCP ports, and sequence
numbers, remains visible.

## Educational Purpose

This project is designed for learning network security,
TCP/IP communication, HTTP, TLS, and network traffic
analysis in a controlled local environment.
