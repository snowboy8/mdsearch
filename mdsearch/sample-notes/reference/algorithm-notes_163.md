# Networking Basics

## OSI Model

| Layer | Name | Protocol Examples |
|-------|------|-------------------|
| 7 | Application | HTTP, FTP, SMTP |
| 6 | Presentation | SSL/TLS |
| 5 | Session | NetBIOS |
| 4 | Transport | TCP, UDP |
| 3 | Network | IP, ICMP |
| 2 | Data Link | Ethernet, WiFi |
| 1 | Physical | Cables, signals |

## TCP vs UDP

- **TCP**: Reliable, ordered, connection-oriented
- **UDP**: Fast, unreliable, connectionless

## DNS Resolution

1. Check local cache
2. Query recursive resolver
3. Root → TLD → Authoritative nameserver
4. Return IP address
