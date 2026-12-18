
# TCP Three-Way Handshake and Sequence Analysis

## Overview

This lab demonstrates how the Transmission Control Protocol (TCP)
establishes a reliable connection between a client and a server.

A simple TCP client and server are implemented using Python sockets.
Wireshark is used to capture and analyze the TCP three-way handshake,
sequence numbers, acknowledgment numbers, data transmission,
and connection termination.

## Learning Objectives

- Understand TCP socket programming.
- Understand the TCP three-way handshake.
- Analyze SYN, ACK, and FIN flags.
- Understand sequence and acknowledgment numbers.
- Understand TCP payload length.
- Observe TCP connection establishment and termination using Wireshark.

## Tools and Technologies

- Python 3
- Python Socket Library
- Wireshark
- Ubuntu Linux
- TCP/IP

## Network Configuration

| Component | Value |
|---|---|
| Server IP | 127.0.0.1 |
| Server Port | 8001 |
| Client IP | 127.0.0.1 |
| Client Port | Dynamically assigned |
| Transport Protocol | TCP |
| Network Interface | Loopback (lo) |

## How to Run

### 1. Start Wireshark

Select the Loopback (lo) interface and start capturing packets.

Apply the following display filter:

```text
tcp.port == 8001
```

### 2. Run the Server

Open a terminal and execute:

```bash
python3 server.py
```

Expected output:

```text
Waiting for a client...
```

### 3. Run the Client

Open another terminal and execute:

```bash
python3 client.py
```

Expected client output:

```text
Received: Hello Client
```

Expected server output:

```text
Connected: ('127.0.0.1', 50001)
Received: Hello Server
```

Note: The client port is dynamically assigned by the operating system.

## TCP Three-Way Handshake

Before exchanging application data, TCP establishes a connection
using three steps:

1. SYN
2. SYN-ACK
3. ACK

The operating system performs the handshake automatically when
the client calls connect().

```text
Client                                  Server
  |                                        |
  |---------- SYN ------------------------>|
  |           Seq = 0                      |
  |           Len = 0                      |
  |                                        |
  |<--------- SYN + ACK -------------------|
  |           Seq = 0                      |
  |           Ack = 1                      |
  |           Len = 0                      |
  |                                        |
  |---------- ACK ------------------------>|
  |           Seq = 1                      |
  |           Ack = 1                      |
  |           Len = 0                      |
  |                                        |
  |       TCP Connection Established       |
```

### Step 1: SYN

The client initiates a TCP connection by sending a SYN segment.

- SYN = 1
- ACK flag = 0
- Seq = 0
- Len = 0

Although the payload length is zero, SYN consumes one sequence number.

### Step 2: SYN-ACK

The server acknowledges the client's SYN and sends its own SYN.

- SYN = 1
- ACK flag = 1
- Seq = 0
- Ack = 1
- Len = 0

The acknowledgment number is calculated as:

Ack = 0 + 1 = 1

### Step 3: ACK

The client acknowledges the server's SYN.

- SYN = 0
- ACK flag = 1
- Seq = 1
- Ack = 1
- Len = 0

The TCP connection is now established.

Note: These are relative sequence numbers displayed by Wireshark.
Actual TCP initial sequence numbers are different.

## TCP Data Transmission

After establishing the connection, the client sends:

```text
Hello Server
```

The message contains 12 bytes.

The server responds with:

```text
Hello Client
```

The response also contains 12 bytes.

```text
Client                                  Server
  |                                        |
  |---------- Hello Server --------------->|
  |           Seq = 1                      |
  |           Ack = 1                      |
  |           Len = 12                     |
  |                                        |
  |<--------- ACK -------------------------|
  |           Seq = 1                      |
  |           Ack = 13                     |
  |           Len = 0                      |
  |                                        |
  |<--------- Hello Client ----------------|
  |           Seq = 1                      |
  |           Ack = 13                     |
  |           Len = 12                     |
  |                                        |
  |---------- ACK ------------------------>|
  |           Seq = 13                     |
  |           Ack = 13                     |
  |           Len = 0                      |
  |                                        |
```

## Expected Wireshark Analysis

| Packet | Direction | Description | Seq | Ack | Len |
|---|---|---|---:|---:|---:|
| 1 | Client to Server | SYN | 0 | - | 0 |
| 2 | Server to Client | SYN-ACK | 0 | 1 | 0 |
| 3 | Client to Server | ACK | 1 | 1 | 0 |
| 4 | Client to Server | Hello Server | 1 | 1 | 12 |
| 5 | Server to Client | ACK | 1 | 13 | 0 |
| 6 | Server to Client | Hello Client | 1 | 13 | 12 |
| 7 | Client to Server | ACK | 13 | 13 | 0 |

The table represents an expected communication sequence.
Actual packet timing, segmentation, and acknowledgment placement
may vary.

## Understanding TCP Fields

| Field | Description |
|---|---|
| Seq | Sequence number of the first payload byte |
| Ack | Next sequence number expected from the other endpoint |
| Len | Number of TCP payload bytes |
| SYN | Establishes and synchronizes a TCP connection |
| ACK | Indicates a valid acknowledgment number |
| FIN | Indicates that the sender has finished sending data |
| PSH | Requests prompt delivery of received data to the application |
| Win | Advertised TCP receive window |

### Sequence and Acknowledgment Calculation

When the client sends 12 bytes starting at sequence number 1,
the server expects sequence number 13 next.

```text
Ack = Seq + Len

Ack = 1 + 12

Ack = 13
```

Important TCP rules:

- TCP counts bytes, not packets.
- SYN consumes one sequence number.
- FIN consumes one sequence number.
- A pure ACK does not consume a sequence number.
- TCP payload length excludes TCP and IP headers.

## TCP Packet Structure

```text
+-------------------------------+
| IP Header                     |
| Minimum 20 bytes (IPv4)       |
+-------------------------------+
| TCP Header                    |
| Minimum 20 bytes              |
+-------------------------------+
| TCP Payload                   |
| Hello Server (12 bytes)       |
+-------------------------------+
```

The minimum IP packet size for this example is:

```text
IP Header  = 20 bytes
TCP Header = 20 bytes
Payload    = 12 bytes

Total      = 52 bytes
```

Actual packet sizes may be larger due to TCP options
and link-layer headers.

## Python Socket Operations

| Function | Description |
|---|---|
| socket() | Creates a socket |
| bind() | Assigns the server IP address and port |
| listen() | Enables incoming TCP connections |
| accept() | Accepts an established TCP connection |
| connect() | Initiates a TCP connection |
| recv() | Receives application data |
| sendall() | Sends application data |
| close() | Closes the socket |

## TCP Connection Termination

After exchanging data, the client and server close their sockets.

TCP normally terminates a connection using FIN and ACK segments.
Each FIN consumes one sequence number.

The operating system manages connection termination automatically.

## Wireshark Capture

<!-- Add the actual Wireshark screenshot here after running the lab. -->

## Conclusion

This lab demonstrates how TCP establishes a connection using
the three-way handshake and provides reliable, ordered byte delivery
through sequence numbers, acknowledgments, and retransmission.

Python sockets provide an interface to TCP, while the operating
system manages TCP headers, connection establishment, data ordering,
acknowledgments, and connection termination.

## Educational Notice

This lab is designed for educational purposes and runs locally
using the loopback interface.

The implementation is intentionally simplified and handles one
connection. A single recv() call is not guaranteed to receive
the entire message in a TCP byte stream.
