# TCP Three-Way Handshake and Sequence Analysis

## Overview

This lab demonstrates how the Transmission Control Protocol (TCP)
establishes a connection, exchanges data, acknowledges received
bytes, and terminates a connection.

A simple TCP client and server are implemented using Python sockets.
Wireshark is used to capture and analyze the actual communication.

## Learning Objectives

- Understand TCP socket programming.
- Understand the TCP three-way handshake.
- Analyze sequence and acknowledgment numbers.
- Understand TCP payload length.
- Analyze TCP connection termination.
- Inspect network traffic using Wireshark.

## Tools and Technologies

- Python 3
- Python Socket Library
- Wireshark
- Ubuntu Linux
- TCP/IP

## Network Configuration

| Component | Value |
|---|---|
| Client IP | 127.0.0.1 |
| Client Port | 39748 |
| Server IP | 127.0.0.1 |
| Server Port | 8001 |
| Transport Protocol | TCP |
| Network Interface | Loopback (lo) |

The client port was dynamically assigned by the operating system
during this experiment.

## How to Run

### 1. Start Wireshark

Select the Loopback (lo) interface and start capturing traffic.

Apply the following display filter:

```text
tcp.port == 8001
```

### 2. Run the Server

```bash
python3 server.py
```

### 3. Run the Client

```bash
python3 client.py
```

The client sends:

```text
Hello Server
```

The server responds:

```text
Hello Client
```

Each message contains 12 bytes.

## Wireshark Capture

The following screenshot shows the actual TCP communication
captured during the experiment.

![Wireshark Capture](./images/wireshark-capture.png)

The complete communication consists of 10 packets, divided
into three phases:

- Packets 1-3: Connection establishment.
- Packets 4-7: Data transmission.
- Packets 8-10: Connection termination.

## TCP Communication Diagram

The following diagram illustrates the captured communication,
including sequence numbers, acknowledgment numbers,
and TCP payload lengths.

![TCP Communication Diagram](./images/tcp-diagram.png)

## Phase 1: TCP Three-Way Handshake

Before exchanging application data, TCP establishes a connection
using SYN, SYN-ACK, and ACK segments.

| Packet | Direction | Flags | Seq | Ack | Len |
|---|---|---|---:|---:|---:|
| 1 | Client → Server | SYN | 0 | - | 0 |
| 2 | Server → Client | SYN, ACK | 0 | 1 | 0 |
| 3 | Client → Server | ACK | 1 | 1 | 0 |

### Packet 1: SYN

The client initiates the TCP connection.

- Seq = 0
- Len = 0

Although SYN contains no application data, it consumes
one sequence number.

### Packet 2: SYN-ACK

The server acknowledges the client's SYN and sends its own SYN.

- Seq = 0
- Ack = 1
- Len = 0

The acknowledgment number is calculated as:

```text
Ack = 0 + 1 = 1
```

### Packet 3: ACK

The client acknowledges the server's SYN.

- Seq = 1
- Ack = 1
- Len = 0

The TCP connection is now established.

## Phase 2: TCP Data Transmission

After establishing the connection, the client and server
exchange application data.

| Packet | Direction | Flags | Seq | Ack | Len |
|---|---|---|---:|---:|---:|
| 4 | Client → Server | PSH, ACK | 1 | 1 | 12 |
| 5 | Server → Client | ACK | 1 | 13 | 0 |
| 6 | Server → Client | PSH, ACK | 1 | 13 | 12 |
| 7 | Client → Server | ACK | 13 | 13 | 0 |

### Packet 4: Client Message

The client sends:

```text
Hello Server
```

- Seq = 1
- Ack = 1
- Len = 12

### Packet 5: Server Acknowledgment

The server acknowledges the 12 received bytes.

```text
Ack = 1 + 12 = 13
```

The server expects sequence number 13 next.

### Packet 6: Server Response

The server sends:

```text
Hello Client
```

- Seq = 1
- Ack = 13
- Len = 12

### Packet 7: Client Acknowledgment

The client acknowledges the 12 received bytes.

```text
Ack = 1 + 12 = 13
```

Both endpoints now expect sequence number 13
from each other.

## Phase 3: TCP Connection Termination

After exchanging data, the client and server close
the TCP connection.

| Packet | Direction | Flags | Seq | Ack | Len |
|---|---|---|---:|---:|---:|
| 8 | Client → Server | FIN, ACK | 13 | 13 | 0 |
| 9 | Server → Client | FIN, ACK | 13 | 14 | 0 |
| 10 | Client → Server | ACK | 14 | 14 | 0 |

### Packet 8: Client FIN

The client indicates that it has finished sending data.

- Seq = 13
- Ack = 13
- Len = 0

FIN consumes one sequence number.

### Packet 9: Server FIN-ACK

The server acknowledges the client's FIN and sends its own FIN.

```text
Ack = 13 + 1 = 14
```

### Packet 10: Final ACK

The client acknowledges the server's FIN.

```text
Ack = 13 + 1 = 14
```

Both directions of the TCP connection have now been closed.

## Understanding TCP Fields

| Field | Description |
|---|---|
| Seq | Sequence number |
| Ack | Next expected sequence number |
| Len | TCP payload length in bytes |
| SYN | Synchronizes sequence numbers |
| ACK | Indicates a valid acknowledgment number |
| FIN | Indicates that the sender has finished sending data |
| PSH | Requests prompt delivery of data to the application |
| Win | Advertised TCP receive window |
| MSS | Maximum Segment Size |

### Important TCP Rules

- TCP counts bytes, not packets.
- SYN consumes one sequence number.
- FIN consumes one sequence number.
- Pure ACK segments do not consume sequence numbers.
- TCP payload length excludes TCP and IP headers.
- Each endpoint maintains its own sequence number space.

Wireshark displays relative sequence numbers in this experiment.

## Frame Length vs. TCP Payload Length

Packet 4 has a captured frame length of 78 bytes,
but its TCP payload contains only 12 bytes.

```text
Captured Frame Length = 78 bytes
TCP Payload Length   = 12 bytes
Other Headers        = 66 bytes
```

The remaining bytes represent the captured link-layer,
IP, and TCP headers, including any TCP options.

TCP sequence numbers count application payload bytes,
not the total captured frame length.

## Python Socket Operations

| Function | Responsibility |
|---|---|
| socket() | Creates a TCP socket |
| bind() | Assigns an IP address and port |
| listen() | Enables incoming TCP connections |
| accept() | Accepts an established TCP connection |
| connect() | Initiates the TCP connection |
| sendall() | Sends application data |
| recv() | Receives application data |
| close() | Closes the socket |

The operating system automatically manages TCP headers,
the three-way handshake, sequence numbers, acknowledgments,
retransmissions, and connection termination.

## Wireshark Capture File

The complete packet capture is available below.

[Download TCP Handshake Capture](./tcp-handshake.pcapng)

Open the file in Wireshark to independently analyze:

- TCP three-way handshake.
- TCP and IP headers.
- Sequence and acknowledgment numbers.
- TCP payload contents.
- TCP connection termination.

To inspect the complete application conversation,
right-click a data packet and select:

Follow → TCP Stream

## Experimental Results

| Metric | Result |
|---|---|
| Total captured packets | 10 |
| Connection establishment packets | 3 |
| Data transmission phase packets | 4 |
| Connection termination packets | 3 |
| Client payload | 12 bytes |
| Server payload | 12 bytes |
| Total application data | 24 bytes |
| Final client sequence number | 14 |
| Final server sequence number | 14 |

## Conclusion

This experiment demonstrates the complete TCP connection
lifecycle, from connection establishment to data transmission
and connection termination.

The captured results illustrate how TCP uses sequence numbers
and acknowledgments to track transmitted bytes and provide
reliable, ordered data delivery.

## Educational Notice

This lab is designed for educational purposes and runs locally
using the loopback interface.

The implementation is intentionally simplified and handles
a single client connection. TCP segmentation and acknowledgment
placement may vary between experiments.
