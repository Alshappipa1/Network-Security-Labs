# Rogue DNS Server Analysis

## 1. Overview

This lab demonstrates how trusting a rogue DNS server can redirect
a client to an incorrect website without changing the requested
domain name.

The experiment uses real DNS communication over UDP and HTTP
communication over TCP in a local educational environment.

## 2. Lab Architecture

| Component | File | Address |
|---|---|---|
| Client | client.py | Localhost |
| DNS Resolver | dns_resolver.py | Client process |
| Legitimate DNS Server | dns_server.py | 127.0.0.1:5353 |
| Rogue DNS Server | attacker_simulation.py | 127.0.0.1:5354 |
| Legitimate Website | legitimate_website/index.php | 127.0.0.1:8080 |
| Fake Website | fake_website/index.php | 127.0.0.2:8080 |

![DNS Communication Process](images/dns_process.png)

## 3. Normal DNS Resolution

The client requests the following domain:

    adel-alshappip.local

The DNS resolver communicates with the legitimate DNS server
and receives the correct IP address.

The client then connects to the legitimate website.

## 4. Rogue DNS Server Scenario

This experiment assumes that the client's DNS configuration
has already been compromised.

We manually simulate this condition using an alternative
DNS server configuration.

The DNS resolver trusts the configured server without
independently verifying the authenticity of its DNS records.

As a result, the client receives incorrect DNS information
and connects to the fake website.

The legitimate DNS server remains unchanged.

## 5. DNS Query Analysis

| DNS Field | Normal Scenario | Rogue Scenario |
|---|---|---|
| Query Name | adel-alshappip.local | adel-alshappip.local |
| Query Type | A | A |
| Query Class | IN | IN |
| Transport Protocol | UDP | UDP |
| DNS Destination Port | 5353 | 5354 |
| DNS Response | 127.0.0.1 | 127.0.0.2 |
| HTTP Destination Port | 8080 | 8080 |
| Website | Legitimate | Fake |

UDP does not determine whether a DNS server is legitimate
or malicious. It delivers the message to the destination
specified by the DNS resolver.

## 6. Security Issues

### 6.1 DNS Configuration Trust

File: `client.py`

The client accepts a configurable DNS server and port.

Configurable DNS settings are not inherently vulnerable.
However, unauthorized changes to these settings can cause
the client to trust an unintended DNS server.

### 6.2 Insufficient DNS Response Validation

File: `dns_resolver.py`

The resolver lacks several important security checks:

- Verification of the response sender.
- Verification of the DNS transaction ID.
- Verification of the original DNS question.
- DNSSEC validation.

Parsing a DNS response does not establish its authenticity.

The resolver should validate DNS responses against the
original request and use a trusted DNS configuration.

### 6.3 HTTP Communication

File: `client.py`

The client uses HTTP rather than HTTPS.

HTTP does not provide cryptographic server authentication.
HTTPS with proper certificate validation provides an
additional layer of protection against website impersonation.

## 7. Experimental Results

The client received incorrect DNS information and connected
to the fake website while retaining the original hostname.

The server returned HTTP 200 OK and displayed:

    This is NOT Adel Alshappip's Website

![Rogue DNS Server Results](images/rogue_dns_result.png)

[View Experimental Results](images/rogue_dns_result.png)

## 8. Security Analysis

| Property | Description |
|---|---|
| Attack Model | Rogue DNS Server |
| Target | DNS Resolution |
| Security Weakness | Trusting an unauthorized DNS server |
| Security Properties | Integrity and Authenticity |
| Impact | Website Redirection |
| Experimental Result | Redirection demonstrated |

## 9. Mitigation

- Use trusted DNS servers.
- Protect DNS configuration from unauthorized changes.
- Validate DNS response information.
- Use DNSSEC validation for signed DNS records.
- Use HTTPS with proper certificate validation.
- Monitor unexpected DNS configuration changes.

## 10. Experiment Limitations

This experiment demonstrates the consequences of trusting
a rogue DNS server.

It does not demonstrate:

- Unauthorized DNS configuration modification.
- DNS packet interception.
- DNS response forgery.
- DNS cache poisoning.

## 11. Conclusion

This experiment demonstrates the importance of trust,
integrity, and authenticity in DNS communication.

Incorrect DNS information can redirect a client to an
incorrect website even when the requested domain name
remains unchanged.

## Disclaimer

This lab is intended for educational purposes and defensive
security analysis in an isolated local environment.
