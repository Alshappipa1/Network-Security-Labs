

# ARP Spoofing Attack Analysis

## 1. Overview

Address Resolution Protocol (ARP) is used to map IP addresses to MAC addresses within a local area network (LAN).

ARP Spoofing, also known as ARP Cache Poisoning, occurs when a network device accepts false ARP information and stores an incorrect IP-to-MAC address mapping.

## 2. Normal ARP Communication

![Normal ARP Communication](./Normal_ARP_communication.png)

### How Does ARP Work?

- The client needs the MAC address associated with the router's IP address.
- The client broadcasts an ARP request.
- The legitimate router responds with its MAC address.
- The client stores the correct IP-to-MAC address mapping in its ARP cache.
- Network traffic is sent to the correct device.

## 3. ARP Spoofing Attack

![ARP Spoofing Attack](./ARP_Spoofing_attack.png)

### How Does the Attack Happen?

- The client receives false ARP information.
- The client accepts an incorrect IP-to-MAC address mapping.
- The incorrect mapping is stored in the client's ARP cache.
- Network traffic may be redirected to an unauthorized device instead of the legitimate router.

### Where Is the Vulnerability?

- **Location:** ARP cache of the client or another network device.
- **Protocol:** Address Resolution Protocol (ARP).
- **Problem:** ARP does not provide built-in cryptographic authentication.
- **Scope:** Local Area Network (LAN).

The legitimate router does not necessarily need to be compromised.

### Potential Impact

- Man-in-the-Middle (MITM) attacks.
- Network traffic interception.
- Network traffic redirection.
- Communication disruption.
- Exposure of unencrypted information.

### How to Defend?

- Enable Dynamic ARP Inspection (DAI).
- Enable DHCP Snooping on managed switches.
- Monitor unexpected IP-to-MAC address changes.
- Use static ARP entries where appropriate.
- Use HTTPS and other encrypted communication protocols to protect transmitted data.

## 4. Normal ARP vs. ARP Spoofing

| Feature | Normal ARP | ARP Spoofing |
|---|---|---|
| ARP information | Correct | False |
| IP-to-MAC mapping | Correct | Incorrect |
| ARP cache | Legitimate records | Poisoned records |
| Traffic destination | Legitimate device | Unauthorized device |
| Communication | Normal | Potentially compromised |

## 5. Summary

ARP Spoofing exploits the lack of authentication in the ARP protocol.

The main security issue is the acceptance of incorrect IP-to-MAC address mappings, which can compromise communication within a local network.

This document is intended for educational purposes and network security analysis.
