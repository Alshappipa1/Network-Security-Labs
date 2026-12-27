
# DNS Security Attacks

This document explains three common DNS security attacks, how they occur, where the vulnerabilities exist, and how to defend against them.

## 1. DNS Cache Poisoning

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

## 2. DNS Response Spoofing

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

## 3. Rogue DNS Server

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

## 4. Attack Comparison

| Attack | Affected Component | Main Security Problem |
|---|---|---|
| DNS Cache Poisoning | DNS Resolver (Cache) | Incorrect cached records |
| DNS Response Spoofing | DNS Resolver | Acceptance of forged responses |
| Rogue DNS Server | DNS or Network Configuration | Untrusted DNS server |

## 5. Summary

- **DNS Cache Poisoning:** Storing an incorrect DNS record.
- **DNS Response Spoofing:** Accepting a forged DNS response.
- **Rogue DNS Server:** Using an untrusted DNS server.

DNS Response Spoofing can lead to DNS Cache Poisoning if the forged DNS record is stored in the cache.

This document is intended for educational purposes and DNS security analysis.
