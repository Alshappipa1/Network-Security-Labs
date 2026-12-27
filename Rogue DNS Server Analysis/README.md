
# DNS Security: Attack Analysis and Defense

## 1. Overview

The Domain Name System (DNS) translates domain names into IP addresses, allowing clients to communicate with web servers.

However, weaknesses in DNS configuration, response validation, and cache management can cause clients to receive incorrect IP addresses and connect to unintended destinations.

This document examines three DNS security scenarios:

- DNS Cache Poisoning
- DNS Response Spoofing
- Rogue DNS Server

Each section explains the attack, the affected component, and the corresponding defense mechanisms.

## 2. Normal DNS Resolution

Under normal conditions, DNS resolution follows these steps:

1. The browser requests the IP address of a domain name.
2. The DNS resolver processes the request.
3. If the requested record is not cached, the resolver obtains it from the DNS infrastructure.
4. The resolver returns the correct IP address to the client.
5. The client connects to the destination server.

For the following examples, we assume these illustrative DNS records:

| Domain Name | IP Address |
|---|---|
| www.ade.com | 10.0.0.1 |
| www.kayan.com | 10.0.0.2 |

## 3. DNS Cache Poisoning

### 3.1. Attack Overview

DNS Cache Poisoning occurs when incorrect DNS records are stored in a DNS cache.

The compromised cache may return incorrect IP addresses to clients, redirecting them to unintended destinations.

### 3.2. Attack Diagram

![DNS Cache Poisoning](./DNS_Cache_Poisoning.png)

### 3.3. How the Attack Happens

A false DNS record is accepted and stored in a DNS cache.

When a client requests the affected domain, the resolver may return the incorrect IP address directly from its cache without contacting an external DNS server.

The incorrect record may affect multiple requests until it expires or is removed.

### 3.4. Where Is the Vulnerability?

The primary affected component is the DNS resolver or another DNS component that maintains a cache.

The security weaknesses may include:

- Insufficient DNS response validation.
- Weak cache integrity protection.
- Lack of DNS record authentication.
- Outdated DNS resolver software.

The legitimate authoritative DNS server does not necessarily need to be compromised.

### 3.5. Defense Mechanisms

- Enable DNSSEC validation.
- Validate DNS responses before caching records.
- Implement secure DNS caching policies.
- Keep DNS resolver software updated.
- Monitor DNS cache integrity.
- Remove compromised cache entries after resolving the underlying security weakness.

## 4. DNS Response Spoofing

### 4.1. Attack Overview

DNS Response Spoofing occurs when a DNS resolver or client accepts a forged DNS response instead of an authentic response.

As a result, the client may receive an incorrect IP address for the requested domain.

### 4.2. Attack Diagram

![DNS Response Spoofing](./DNS_Response_Spoofing.png)

### 4.3. How the Attack Happens

The DNS resolver communicates with a legitimate DNS server, but an unauthorized DNS response is introduced into the resolution process.

If the forged response is incorrectly accepted, the resolver may return an incorrect IP address to the client.

If the incorrect record is also stored in the DNS cache, the attack can lead to DNS Cache Poisoning.

### 4.4. Where Is the Vulnerability?

The primary affected component is the DNS resolver and its response validation mechanism.

The security weaknesses may include:

- Insufficient DNS response validation.
- Lack of response authentication.
- Weak DNS communication security.
- Outdated DNS resolver implementations.

The legitimate DNS server may remain fully operational and uncompromised.

### 4.5. Defense Mechanisms

- Implement proper DNS response validation.
- Enable DNSSEC validation.
- Use authenticated and encrypted DNS communication where appropriate.
- Reject unexpected or invalid DNS responses.
- Keep DNS resolver software updated.
- Monitor suspicious DNS activity.

## 5. Rogue DNS Server

### 5.1. Attack Overview

A Rogue DNS Server is a malicious or unauthorized DNS server that provides misleading DNS information to clients or resolvers.

Unlike DNS Response Spoofing, the resolver communicates directly with an untrusted DNS server.

### 5.2. Attack Diagram

![Rogue DNS Server](./Rogue_DNS_Server.png)

### 5.3. How the Attack Happens

The client or DNS resolver uses an unauthorized DNS server instead of a trusted DNS server.

The rogue DNS server provides incorrect DNS information, potentially redirecting the client to an unintended destination.

When DNS settings or query destinations are maliciously changed, this scenario is commonly associated with DNS Hijacking.

### 5.4. Where Is the Vulnerability?

The primary security weakness is related to DNS configuration and server trust.

Affected components may include:

- Client DNS configuration.
- DNS resolver configuration.
- Router DNS configuration.
- Network configuration.
- DNS server selection and authentication.

The rogue DNS server is the malicious component, while the underlying security weakness is the system's acceptance of an untrusted DNS service.

### 5.5. Defense Mechanisms

- Use trusted and authorized DNS servers.
- Protect client and router DNS configurations.
- Monitor unauthorized DNS configuration changes.
- Use DNS over HTTPS (DoH) or DNS over TLS (DoT) with trusted providers.
- Enable DNSSEC validation.
- Restrict unauthorized DNS services through appropriate network security policies.
- Keep network devices and operating systems updated.

## 6. Attack Comparison

| Feature | DNS Cache Poisoning | DNS Response Spoofing | Rogue DNS Server |
|---|---|---|---|
| Main security issue | Cache integrity | Response authenticity | Server trust |
| Primary affected component | DNS cache | DNS resolver | DNS configuration |
| Incorrect DNS response | Yes | Yes | Yes |
| Incorrect record stored in cache | Required | Optional | Optional |
| Unauthorized DNS server required | No | No | Yes |
| DNS configuration modification required | No | No | Not necessarily |
| Legitimate DNS server compromise required | No | No | No |
| Can affect future requests | Yes | If cached | While the rogue server is used |
| Primary defense | Secure caching and validation | Response validation and authentication | Trusted DNS configuration |

## 7. Affected Components

| Component | Security Responsibility |
|---|---|
| Browser / Client | Use trusted DNS services and validate HTTPS certificates. |
| DNS Resolver | Validate DNS responses and protect cached records. |
| DNS Cache | Maintain the integrity of stored DNS records. |
| Legitimate DNS Server | Provide authentic and accurate DNS records. |
| Router / Network | Protect DNS configuration and communication. |

## 8. DNS Security Technologies

### 8.1. DNSSEC

Domain Name System Security Extensions (DNSSEC) use digital signatures to verify the authenticity and integrity of signed DNS records.

DNSSEC helps protect against forged DNS records and DNS Cache Poisoning.

However, DNSSEC does not encrypt DNS traffic.

### 8.2. DNS over HTTPS (DoH)

DNS over HTTPS encrypts DNS communication using HTTPS.

It helps protect DNS queries and responses against unauthorized observation and modification between the client and its configured DNS provider.

### 8.3. DNS over TLS (DoT)

DNS over TLS protects DNS communication using Transport Layer Security (TLS).

It provides encryption, integrity protection, and server authentication when correctly configured.

### 8.4. DNS Response Validation

DNS response validation helps ensure that received DNS responses are associated with legitimate outstanding requests.

Proper validation reduces the risk of accepting unauthorized or forged DNS responses.

## 9. Security Limitations

DNSSEC, DoH, and DoT address different security requirements.

| Technology | Encryption | Integrity | Authentication |
|---|---|---|---|
| Traditional DNS | No | No cryptographic protection | No cryptographic authentication |
| DNSSEC | No | DNS record integrity | Signed DNS record authenticity |
| DoH | Yes | Transport integrity | DNS provider authentication |
| DoT | Yes | Transport integrity | DNS provider authentication |

Encrypted DNS communication alone does not guarantee that the selected DNS provider is trustworthy.

Similarly, DNSSEC protects signed DNS records but does not provide DNS traffic confidentiality.

These technologies complement each other and should be combined with secure DNS configuration and proper response validation.

## 10. Conclusion

DNS Cache Poisoning, DNS Response Spoofing, and Rogue DNS Servers represent different security weaknesses within the DNS resolution process.

- DNS Cache Poisoning compromises the integrity of stored DNS records.
- DNS Response Spoofing compromises the authenticity of DNS responses.
- Rogue DNS Servers compromise trust in the selected DNS service.

These scenarios can overlap. For example, DNS Response Spoofing can lead to DNS Cache Poisoning if a forged record is stored in the resolver's cache.

Understanding these differences is important for identifying affected components, analyzing DNS security weaknesses, and implementing appropriate defense mechanisms.

## 11. Educational Purpose

This material is intended for educational purposes, network security analysis, and understanding DNS security mechanisms in controlled and authorized environments.
