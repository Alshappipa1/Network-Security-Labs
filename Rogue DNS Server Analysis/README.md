# Rogue DNS Server Analysis

## 1. Overview

This lab demonstrates how a rogue DNS server can redirect a
client to an incorrect website by returning false DNS information.

The experiment uses real DNS communication over UDP and HTTP
communication over TCP within a local loopback environment.

The legitimate DNS server remains unchanged throughout
the experiment.

## 2. Lab Architecture

| Component | File | Address |
|---|---|---|
| Client | client.py | Localhost |
| DNS Resolver | dns_resolver.py | Client process |
| Legitimate DNS Server | dns_server.py | 127.0.0.1:5353 |
| Rogue DNS Server | attacker_simulation.py | 127.0.0.1:5354 |
| Legitimate Website | legitimate_website/index.php | 127.0.0.1:8080 |
| Fake Website | fake_website/index.php | 127.0.0.2:8080 |

```text
┌──────────────────────────────────────────────────────────────┐
│                   LOOPBACK (127.0.0.0/8)                     │
│                                                              │
│                    ┌──────────────────┐                      │
│                    │    client.py     │                      │
│                    │        +         │                      │
│                    │ dns_resolver.py  │                      │
│                    └────────┬─────────┘                      │
│                             │                                │
│                     DNS Query (UDP)                          │
│                             │                                │
│              ┌──────────────┴──────────────┐                 │
│              ▼                             ▼                 │
│   ┌────────────────────┐       ┌────────────────────┐       │
│   │ Legitimate DNS     │       │ Rogue DNS          │       │
│   │ 127.0.0.1:5353     │       │ 127.0.0.1:5354     │       │
│   └──────────┬─────────┘       └──────────┬─────────┘       │
│              │                             │                 │
│       Correct answer                Incorrect answer         │
│         127.0.0.1                      127.0.0.2             │
│              │                             │                 │
│              └──────────────┬──────────────┘                 │
│                             ▼                                │
│                    ┌──────────────────┐                      │
│                    │      Client      │                      │
│                    └────────┬─────────┘                      │
│                             │                                │
│                      HTTP GET (TCP)                          │
│                             │                                │
│              ┌──────────────┴──────────────┐                 │
│              ▼                             ▼                 │
│   ┌────────────────────┐       ┌────────────────────┐       │
│   │ Legitimate Website │       │ Fake Website       │       │
│   │ 127.0.0.1:8080     │       │ 127.0.0.2:8080     │       │
│   │ "Welcome..."       │       │ "This is NOT..."   │       │
│   └────────────────────┘       └────────────────────┘       │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

The diagram illustrates two separate scenarios. The resolver
communicates with only one DNS server per request, depending
on the client's DNS configuration.

![DNS Communication Process](images/dns_process.png)

## 3. Normal DNS Resolution

The client requests the following domain:

    adel-alshappip.local

The DNS resolver communicates with the legitimate DNS server
and receives the correct IP address.

    DNS Answer: 127.0.0.1

The client then connects to the legitimate website.

## 4. Rogue DNS Server Scenario

### Assumption

The experiment assumes that the client's DNS configuration
has already been compromised.

This condition is represented by a manually selected alternative
DNS server configuration.

The experiment does not demonstrate how an attacker compromises
the client's DNS configuration.

### Result

The rogue DNS server returns incorrect DNS information.

The client trusts the returned IP address and connects to the
fake website while retaining the original requested domain name.

The legitimate DNS server remains unchanged.

## 5. DNS Query and Response Analysis

| DNS Field | Normal Scenario | Rogue Scenario |
|---|---|---|
| Query Name | adel-alshappip.local | adel-alshappip.local |
| Query Type | A | A |
| Query Class | IN | IN |
| Transport Protocol | UDP | UDP |
| DNS Server (IP:Port) | 127.0.0.1:5353 | 127.0.0.1:5354 |
| Returned IP | 127.0.0.1 | 127.0.0.2 |
| HTTP Port | 8080 | 8080 |
| Website | Legitimate | Fake |

Both DNS servers run on the same loopback IP address but
listen on different UDP ports.

UDP does not determine whether a DNS server is legitimate
or malicious. It transports DNS messages to the configured
destination.

## 6. Root Cause and Security Analysis

### 6.1 Traditional DNS Trust Model

Traditional DNS, as defined in RFC 1035, provides no inherent
cryptographic authentication or integrity protection for
DNS records.

The DNS header contains a 16-bit Transaction ID (TXID),
which is used to associate a response with its corresponding
query.

However, the TXID is not a cryptographic authentication
mechanism. It does not authenticate the responder's identity
or guarantee the integrity of the returned DNS information.

A correctly formatted DNS response does not necessarily
contain authentic or correct information.

### 6.2 Insufficient DNS Response Validation

File: `dns_resolver.py`

The resolver extracts IPv4 addresses from the DNS answer
section using the `parse_response()` function.

However, the current implementation lacks several ordinary
DNS response validation safeguards.

| Validation Check | Purpose | Implemented |
|---|---|---|
| Transaction ID (TXID) | Associate the response with the original query | No |
| Question Section | Verify the requested name, type, and class | No |
| Source IP and Port | Verify the expected response sender | No |
| QR Bit | Verify that the message is a DNS response | No |
| RCODE Handling | Prevent connection attempts based on unsuccessful DNS responses | Incomplete |
| DNSSEC Validation | Cryptographically authenticate signed DNS records | No |

The resolver extracts the response code (RCODE), but the
client does not explicitly require a successful response
code before using a returned IP address.

These missing validation checks represent additional
implementation weaknesses in the educational resolver.

However, their absence is not required for the demonstrated
rogue DNS scenario to succeed.

Even a resolver that performs ordinary DNS response validation
may accept false information from a configured DNS server
unless the information can be independently authenticated.

### 6.3 Client Trust

File: `client.py`

The client uses the IP address returned by the DNS resolver
as the destination for its HTTP connection.

The client does not independently authenticate the returned
DNS record.

Additionally, HTTP does not provide cryptographic server
authentication, unlike HTTPS with proper certificate validation.

### 6.4 Is This a Programming Bug?

The demonstrated rogue DNS scenario does not require the
exploitation of a programming bug.

The rogue DNS server returns false DNS information to a
client that already trusts it.

The primary security issue is the trust relationship between
the client and its configured DNS server, combined with the
lack of cryptographic authentication in traditional DNS.

The resolver's implementation weaknesses are separate
security concerns.

> The rogue DNS server does not need to exploit a bug.
> It provides false information that traditional DNS alone
> cannot cryptographically authenticate.

## 7. Experimental Results

### Rogue DNS Server

The rogue DNS server log confirms that it processed the
domain request and returned an incorrect IP address.

```text
[ROGUE] Listening on 127.0.0.1:5354
[ROGUE] Spoofing adel-alshappip.local -> 127.0.0.2
```

### Client

The client successfully connected to the incorrect website
while retaining the original requested domain name.

```text
Requested Domain: adel-alshappip.local
Resolved IP: 127.0.0.2
HTTP Status: 200 OK
Website: Incorrect Website
```

The returned website displayed:

```text
This is NOT Adel Alshappip's Website
This is an incorrect destination.
Requested Host: adel-alshappip.local
```

### Results Screenshot

![Rogue DNS Server Results](images/rogue_dns_result.png)

[View Experimental Results](images/rogue_dns_result.png)

## 8. Security Summary

| Property | Description |
|---|---|
| Attack Model | Rogue DNS Server |
| Target | DNS Resolution |
| Root Cause | Trusting an unauthorized DNS server |
| Protocol Limitation | Lack of inherent cryptographic authentication |
| Implementation Weakness | Insufficient DNS response validation |
| Security Properties | Integrity and Authenticity |
| Impact | Website Redirection |
| Programming Bug Exploitation | Not required |
| DNS Cache Poisoning | Not demonstrated |
| DNS Response Forgery | Not demonstrated |
| Result | Successfully demonstrated |

## 9. Mitigation

| Mitigation | Purpose |
|---|---|
| Trusted DNS Servers | Reduce exposure to unauthorized DNS services |
| DNS Configuration Protection | Prevent unauthorized configuration changes |
| DNSSEC | Authenticate signed DNS records |
| DNS over HTTPS (DoH) | Protect communication with the selected DNS server |
| DNS over TLS (DoT) | Encrypt and authenticate DNS transport |
| HTTPS | Authenticate the destination website |
| Security Monitoring | Detect unexpected DNS configuration changes |

DNSSEC provides DNS record authentication, while DoH and
DoT protect communication with the selected DNS server.

Encrypted DNS transport alone does not guarantee that
a malicious DNS server returns truthful information.

## 10. Experiment Limitations

This experiment demonstrates the consequences of trusting
a rogue DNS server.

It does not demonstrate:

- Unauthorized modification of DNS configuration.
- DNS packet interception.
- Off-path DNS response forgery.
- DNS cache poisoning.

The legitimate DNS server remains unchanged, and the
resolver does not implement DNS caching.

## 11. Tools and Technologies

- Python 3
- PHP
- DNS
- UDP
- TCP
- HTTP
- Ubuntu
- VirtualBox

## 12. References

- RFC 1035 — Domain Names: Implementation and Specification
- RFC 4033 — DNS Security Introduction and Requirements
- RFC 4035 — Protocol Modifications for the DNS Security Extensions
- RFC 5452 — Measures for Making DNS More Resilient against Forged Answers
- RFC 7858 — Specification for DNS over Transport Layer Security
- RFC 8484 — DNS Queries over HTTPS

## 13. Conclusion

This lab demonstrates how trusting a rogue DNS server can
redirect a client to an incorrect website without changing
the requested domain name.

The experiment demonstrates a DNS trust problem rather
than the exploitation of a specific programming bug.

It also identifies additional response validation weaknesses
in the educational DNS resolver.

The results highlight the importance of trust, integrity,
and authenticity in DNS communication.

## Disclaimer

This lab is intended for educational purposes and defensive
security analysis in an isolated local environment.
