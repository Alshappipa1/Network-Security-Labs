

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

# DNS Security Attacks


## 3. Attack Comparison

| Attack | Affected Component | How the Attack Happens | Main Security Weakness | Primary Defense |
|---|---|---|---|---|
| DNS Cache Poisoning | DNS Resolver (Cache) | Incorrect DNS records are stored in the cache and returned to future requests. | Lack of cache integrity and response validation. | DNSSEC and secure cache management. |
| DNS Response Spoofing | DNS Resolver | The resolver queries a legitimate DNS server but accepts a forged response. | Insufficient response validation and authentication. | DNSSEC and strict response validation. |
| Rogue DNS Server | DNS Resolver / Network Configuration | The resolver communicates with a malicious DNS server instead of a trusted server. | Untrusted DNS server selection or compromised DNS configuration. | Trusted DNS servers and secure DNS configuration. |

### Key Differences

- **DNS Cache Poisoning:** Storing the wrong DNS record.
- **DNS Response Spoofing:** Accepting the wrong DNS response.
- **Rogue DNS Server:** Communicating with the wrong DNS server.

DNS Response Spoofing can lead to DNS Cache Poisoning if the forged response is stored in the resolver's cache.


## 4. DNS Cache Poisoning

![DNS Cache Poisoning](./DNS_Cache_Poisoning.png)

### How Does the Attack Happen?

- An incorrect DNS record is stored in the DNS resolver's cache.
- The browser requests the IP address of `www.ade.com`.
- The resolver returns the incorrect IP address from its cache.
- Future requests may receive the same incorrect IP address until the cached record expires or is removed.

### Where Is the Vulnerability?

- **Location:** DNS Resolver (DNS Cache).
- **Problem:** Insufficient response validation and cache integrity protection.
- The legitimate DNS server does not need to be compromised.

### How to Defend?

- Enable DNSSEC validation.
- Validate DNS responses before caching them.
- Monitor DNS cache integrity.
- Remove poisoned records after fixing the vulnerability.
- Keep DNS resolver software updated.

## 5. DNS Response Spoofing

![DNS Response Spoofing](./DNS_Response_Spoofing.png)

### How Does the Attack Happen?

- The browser requests the IP address of `www.ade.com`.
- The DNS resolver sends a query to the legitimate DNS server.
- The resolver receives a forged DNS response.
- The vulnerable resolver accepts the incorrect response and returns the wrong IP address to the browser.

### Where Is the Vulnerability?

- **Location:** DNS Resolver.
- **Problem:** Insufficient DNS response validation and authentication.
- The legitimate DNS server does not need to be compromised.

### How to Defend?

- Implement proper DNS response validation.
- Enable DNSSEC validation.
- Reject unexpected or invalid DNS responses.
- Use authenticated DNS communication where appropriate.
- Keep DNS resolver software updated.

## 6. Rogue DNS Server

![Rogue DNS Server](./Rogue_DNS_Server.png)

### How Does the Attack Happen?

- The browser requests the IP address of `www.ade.com`.
- The DNS resolver communicates with a rogue DNS server instead of a trusted DNS server.
- The rogue DNS server returns an incorrect IP address.
- The browser may connect to an unintended website.

### Where Is the Vulnerability?

- **Location:** DNS Resolver or Network Configuration.
- **Problem:** Using an unauthorized or untrusted DNS server.
- The rogue DNS server is the malicious component.

### How to Defend?

- Use trusted DNS servers.
- Protect DNS and router configurations.
- Monitor unauthorized DNS configuration changes.
- Use DNS over HTTPS (DoH) or DNS over TLS (DoT) with trusted providers.
- Enable DNSSEC validation.



## 7. Summary

- **DNS Cache Poisoning:** Storing an incorrect DNS record.
- **DNS Response Spoofing:** Accepting a forged DNS response.
- **Rogue DNS Server:** Using an untrusted DNS server.

DNS Response Spoofing can lead to DNS Cache Poisoning if the forged DNS record is stored in the cache.

This document is intended for educational purposes and DNS security analysis.
