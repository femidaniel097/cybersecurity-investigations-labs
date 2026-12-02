# SOC-004 — Network Security Triage, Process Correlation and DNS Failure Investigation

## 1. Laboratory Overview

| Attribute | Description |
|---|---|
| Laboratory ID | SOC-004 |
| Learning Day | Day 15 |
| Investigation Period | 1–2 December 2026 |
| Category | SOC Analysis, Network Security and Linux Investigation |
| Operating System | Ubuntu 26.04.1 LTS |
| Virtualisation Platform | Oracle VirtualBox |
| Network Configuration | NAT |
| Host Operating System | Windows |
| Investigation Status | Practical investigation completed with documented limitations |
| Assessment Score | 106/115 (92.17%) |

## 2. Introduction

This laboratory focused on investigating network activity, identifying processes responsible for network communication, correlating Linux socket information and distinguishing legitimate system behaviour from potentially suspicious activity.

During the controlled HTTPS experiment, an unexpected DNS resolution failure occurred. Rather than immediately modifying network configurations, I conducted a structured investigation to identify the affected protocols, isolate the network path associated with the failure and establish whether the issue originated from the Ubuntu virtual machine, Windows host or shared network infrastructure.

The laboratory also included an investigation into changes in the CUPS service process identity, socket inodes and service lifecycle.

## 3. Investigation Objectives

- Identify listening TCP and UDP sockets.
- Distinguish local-only services from wildcard listeners.
- Identify processes responsible for network communication.
- Investigate process ownership and parent-child relationships.
- Correlate process file descriptors with kernel socket inodes.
- Verify executable package ownership.
- Investigate unexpected DNS resolution failures.
- Compare TCP and UDP DNS communication.
- Perform cross-platform network troubleshooting.
- Analyse TCP connection establishment, data transfer and termination.
- Attribute an established HTTPS connection to its responsible process.
- Reconstruct a Linux service lifecycle using system logs.
- Document findings without making unsupported security conclusions.

## 4. Investigation Environment

| Component | Observed Configuration |
|---|---|
| Network interface | enp0s3 |
| IPv4 address | 10.0.2.15/24 |
| Default gateway | 10.0.2.2 |
| VM MAC address | 08:00:27:7c:2c:ba |
| Gateway MAC address | 52:54:00:12:35:00 |
| Original physical router | 192.168.101.1 |
| Test domain | example.com |
| External DNS servers | 8.8.8.8 and 1.1.1.1 |
| Alternative network | Mobile hotspot |

All activities were performed within an authorised personal laboratory environment.

## 5. Tools and Commands

| Tool | Investigation Purpose |
|---|---|
| ss | Socket enumeration and process attribution |
| ps | Process identity and hierarchy |
| readlink | Executable path identification |
| ls | File descriptor and socket inspection |
| dpkg | Installed package ownership verification |
| systemctl | Service configuration and operational status |
| journalctl | Service lifecycle investigation |
| ip | Interface, routing and neighbour inspection |
| ping | ICMP connectivity testing |
| resolvectl | DNS configuration inspection |
| dig | DNS protocol investigation |
| nslookup | Windows DNS investigation |
| tcpdump | Network packet capture and analysis |
| curl | Controlled HTTPS traffic generation |
| grep | Evidence filtering |
| sort | Duplicate output removal |
| tee | Persistent terminal output recording |

## 6. Laboratory Workspace

The investigation workspace was established under:

```bash
~/security-labs/day15-network-triage
```

This directory was used to organise laboratory activities and record socket evidence.

---

## 7. Stage One — Network Socket Enumeration

### Commands

```bash
sudo ss -tulnp
```

```bash
sudo ss -tnp state established
```

```bash
ss -s
```

### Command Options

| Option | Function |
|---|---|
| -t | Display TCP sockets |
| -u | Display UDP sockets |
| -l | Display listening sockets |
| -n | Display numerical addresses and ports |
| -p | Display associated processes |
| -s | Display socket statistics |
| -e | Display extended socket information |

### Observed Listening Services

| Protocol | Local Address | Process | PID | FD |
|---|---|---|---:|---:|
| UDP | 127.0.0.54:53 | systemd-resolved | 375 | 18 |
| UDP | 127.0.0.53:53 | systemd-resolved | 375 | 16 |
| UDP | 127.0.0.1:323 | chronyd | 968 | 4 |
| UDP | [::1]:323 | chronyd | 968 | 5 |
| UDP | 0.0.0.0:5353 | avahi-daemon | 798 | 12 |
| UDP | [::]:5353 | avahi-daemon | 798 | 13 |
| TCP | 127.0.0.1:631 | cupsd | 1183 | 7 |
| TCP | [::1]:631 | cupsd | 1183 | 6 |
| TCP | 127.0.0.54:53 | systemd-resolved | 375 | 19 |
| TCP | 127.0.0.53:53 | systemd-resolved | 375 | 17 |

### Service Interpretation

| Port | Service | Function |
|---|---|---|
| 53 | systemd-resolved | Local DNS resolution |
| 323 | chronyd | Chrony monitoring and command interface |
| 5353 | avahi-daemon | Multicast DNS and local service discovery |
| 631 | cupsd | Internet Printing Protocol |

### Socket Summary

The initial socket summary reported:

```text
Total: 782

TCP: 4
Established: 0

RAW: 1
UDP: 9
TCP: 4
INET: 14
FRAG: 0
```

The total socket count includes socket types beyond ordinary TCP and UDP internet connections.

No established TCP connection was observed during the initial snapshot.

### Security Interpretation

Most identified services were bound to loopback addresses.

Avahi was bound to wildcard IPv4 and IPv6 addresses, which warrants consideration when reviewing local service exposure.

However, wildcard binding alone does not establish internet accessibility. Firewall rules, routing, NAT configuration and application behaviour must also be considered.

The absence of established TCP connections at one point in time does not establish that the system has no network activity or security compromise.

---

## 8. Stage Two — Network Baseline Comparison

### Commands

```bash
ip -4 neigh show dev enp0s3
```

```bash
cat ~/security-labs/day14-arp-routing/arp-baseline.txt
```

### Current Observation

```text
10.0.2.2 lladdr 52:54:00:12:35:00 STALE
```

### Previous Baseline

```text
10.0.2.2 lladdr 52:54:00:12:35:00 REACHABLE
```

### Analysis

The gateway IP-to-MAC mapping remained consistent with the baseline established during NET-SEC-002.

The neighbour state changed from REACHABLE to STALE.

This is consistent with ordinary neighbour-cache ageing and does not independently indicate ARP spoofing.

No unexpected gateway MAC address was observed.

---

## 9. Stage Three — Process Identity and Executable Investigation

### Command

```bash
ps -p 375,968,798,1183 -o pid,ppid,user,%cpu,%mem,etime,args
```

### Observed Process Information

| PID | PPID | User | Process |
|---:|---:|---|---|
| 375 | 1 | systemd-resolve | systemd-resolved |
| 968 | 800 | _chrony | chronyd |
| 798 | 1 | avahi | avahi-daemon |
| 1183 | 1 | root | cupsd |

The systemd-resolved username was initially truncated and subsequently verified using a wider output field.

### Executable Path Verification

```bash
sudo readlink -f /proc/375/exe
sudo readlink -f /proc/968/exe
sudo readlink -f /proc/798/exe
sudo readlink -f /proc/1183/exe
```

### Results

```text
/usr/lib/systemd/systemd-resolved
/usr/sbin/chronyd
/usr/sbin/avahi-daemon
/usr/sbin/cupsd
```

The observed executable paths were consistent with the expected installed services.

### Security Consideration

A legitimate process name or executable path does not independently establish that a process is trustworthy.

Executable replacement, process masquerading, code injection and other forms of abuse can occur within apparently legitimate process contexts.

Additional evidence may be required, including executable integrity, process ancestry, command-line arguments, network behaviour and historical activity.

---

## 10. Stage Four — Parent Process Investigation

The initial process investigation identified PID 800 as the parent of chronyd.

### Command

```bash
ps -p 800,968 -o pid,ppid,user,args
```

### Actual Output

```text
PID    PPID USER     COMMAND
800       1 root     /bin/sh /usr/lib/systemd/scripts/chronyd-starter.sh -
968     800 _chrony  /usr/sbin/chronyd -n -F 1
```

### Process Hierarchy

```text
systemd (PID 1)
    |
    +-- chronyd-starter.sh (PID 800)
            |
            +-- chronyd (PID 968)
```

### Analysis

The parent process was identified as the Chrony startup script running through the shell interpreter.

The chronyd process was operating under the dedicated `_chrony` service account.

This configuration is consistent with legitimate service startup and privilege reduction.

The `-n` option runs chronyd in the foreground, while `-F 1` enables a seccomp system-call filter.

### Full Service Username Verification

```bash
ps -p 375 -o pid,user:25,args
```

```text
PID USER                      COMMAND
375 systemd-resolve           /usr/lib/systemd/systemd-resolved
```

---

## 11. Stage Five — Package Ownership Verification

### Commands

```bash
dpkg -S /usr/lib/systemd/systemd-resolved
dpkg -S /usr/sbin/chronyd
dpkg -S /usr/sbin/avahi-daemon
dpkg -S /usr/sbin/cupsd
```

### Actual Output

```text
systemd-resolved: /usr/lib/systemd/systemd-resolved
chrony: /usr/sbin/chronyd
avahi-daemon: /usr/sbin/avahi-daemon
cups-daemon: /usr/sbin/cupsd
```

### Result

All four executable paths had corresponding installed package ownership records.

### Investigative Limitation

Package ownership verification is not equivalent to executable integrity verification.

The package database may continue to associate a file with a legitimate package even if the file has been modified or replaced.

No independent executable integrity or digital signature verification was performed during this stage.

---

## 12. Stage Six — UDP Socket Investigation

### Command

```bash
sudo ss -uanp
```

### Selected Observation

```text
ESTAB 0 0 10.0.2.15%enp0s3:68 10.0.2.2:67
users:(("NetworkManager",pid=929,fd=26))
```

### Interpretation

| Attribute | Value |
|---|---|
| Transport protocol | UDP |
| Local port | 68 |
| Remote port | 67 |
| Process | NetworkManager |
| PID | 929 |
| File descriptor | 26 |
| Associated service | DHCP |

The observed socket was consistent with DHCP client communication.

### UDP ESTAB Versus TCP ESTAB

UDP is connectionless and does not perform a TCP-style three-way handshake.

An ESTAB state displayed for a UDP socket indicates that the local socket has been associated with a peer address and port.

It does not independently establish that the remote endpoint is available or that communication has succeeded.

The DHCP Discover, Offer, Request and Acknowledgement sequence was not captured during this exercise.

### Socket Count Discrepancy

The initial socket summary reported nine UDP sockets, while the listening and subsequent UDP socket listings displayed different counts.

The additional DHCP socket explained part of the difference.

The remaining discrepancy was not conclusively resolved because the commands represented separate snapshots of a dynamic system.

---

## 13. Stage Seven — SSH Security Control Verification

### Commands

```bash
systemctl is-active ssh.socket
systemctl is-enabled ssh.socket
systemctl is-active ssh.service
```

### Actual Output

```text
inactive
disabled
inactive
```

### Interpretation

The SSH socket remained disabled and inactive, while the SSH service was also inactive.

No SSH listener was identified in the initial listening socket enumeration.

This confirmed that the SSH exposure reduction implemented during an earlier Linux security laboratory remained effective at the time of observation.

---

## 14. Stage Eight — Unexpected DNS Resolution Failure

During the initial controlled HTTPS experiment, curl failed to resolve the target domain.

### Command

```bash
curl -4 --http1.1 --noproxy '*' \
--limit-rate 50 \
--max-time 30 \
-o /dev/null \
https://example.com/
```

### Observed Error

```text
curl: (6) Could not resolve host: example.com
```

The simultaneous HTTPS packet capture recorded:

```text
0 packets captured
0 packets received by filter
0 packets dropped by kernel
```

### Initial Assessment

The failure occurred during hostname resolution, before an HTTPS connection could be established.

Rather than immediately modifying DNS settings, I investigated connectivity, routing, DNS configuration and transport-layer communication.

---

## 15. Stage Nine — Network Connectivity Investigation

### Commands

```bash
ip -br addr
ip route
ping -c 3 -W 2 10.0.2.2
ping -c 3 -W 2 8.8.8.8
resolvectl status
```

### Observed Interface Configuration

```text
lo       UNKNOWN 127.0.0.1/8 ::1/128
enp0s3   UP      10.0.2.15/24
```

### Routing Table

```text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
```

### Connectivity Results

| Destination | Packets Sent | Received | Packet Loss | Average RTT |
|---|---:|---:|---:|---:|
| 10.0.2.2 | 3 | 3 | 0% | 2.780 ms |
| 8.8.8.8 | 3 | 3 | 0% | 18.152 ms |

### DNS Configuration

```text
resolv.conf mode: stub

Current DNS Server: fd17:625c:f037:2::3

DNS Servers:
10.126.64.75
fd17:625c:f037:2::3

Default Route: yes
```

### Analysis

The virtual machine had a valid IPv4 address, default route and successful ICMP connectivity to both the local gateway and an external IP address.

The issue was therefore not a complete loss of network connectivity.

Successful ICMP communication does not guarantee successful UDP or TCP communication.

---

## 16. Stage Ten — DNS Transport Protocol Investigation

### Default Resolver Test

```bash
dig example.com A +time=3 +tries=1
```

### Result

```text
communications error to 127.0.0.53#53: timed out
no servers could be reached
```

### Direct UDP DNS Tests

```bash
dig @8.8.8.8 example.com A +time=3 +tries=1
dig @1.1.1.1 example.com A +time=3 +tries=1
dig @10.126.64.75 example.com A +time=3 +tries=1
dig @fd17:625c:f037:2::3 example.com A +time=3 +tries=1
```

All four direct UDP DNS tests timed out.

### TCP DNS Test

```bash
dig @8.8.8.8 example.com A +tcp +time=3 +tries=1
```

### Selected Actual Output

```text
status: NOERROR

ANSWER SECTION:
example.com.  300  IN  A  172.66.147.243
example.com.  300  IN  A  104.20.23.154

Query time: 95 msec
SERVER: 8.8.8.8#53(8.8.8.8) (TCP)
```

### Comparative Results

| Destination | Transport | Result |
|---|---|---|
| Local DNS stub | UDP | Failed |
| Google DNS | UDP | Failed |
| Cloudflare DNS | UDP | Failed |
| Private DNS server | UDP | Failed |
| Configured IPv6 DNS | UDP | Failed |
| Google DNS | TCP | Successful |

### Interpretation

DNS communication was successful over TCP port 53 but unsuccessful over UDP port 53 across the tested resolvers.

This established a transport-specific communication problem rather than a complete DNS service failure.

Potential explanations included UDP filtering, forwarding problems and network infrastructure malfunction.

The exact responsible component remained unidentified.

---

## 17. Stage Eleven — DNS Packet Capture

### Terminal One

```bash
sudo tcpdump -i enp0s3 -nn -vv 'port 53 or icmp or icmp6'
```

### Terminal Two

```bash
dig @8.8.8.8 example.com A +time=3 +tries=1
```

### Actual Packet Observation

```text
09:54:47.926868 IP
(tos 0x0, ttl 64, id 31859, offset 0,
flags [none], proto UDP (17), length 80)

10.0.2.15.53066 > 8.8.8.8.53:
[bad udp cksum 0x1c6c -> 0xeca4!]
4232+ [1au] A? example.com.
ar: . OPT UDPsize=1232
[COOKIE de79d5577eea0f49] (52)
```

### Capture Statistics

```text
1 packet captured
1 packet received by filter
0 packets dropped by kernel
```

### Packet Analysis

| Field | Value |
|---|---|
| Source IP | 10.0.2.15 |
| Destination IP | 8.8.8.8 |
| Source port | 53066 |
| Destination port | 53 |
| IP protocol number | 17 |
| Transport protocol | UDP |
| IPv4 TTL | 64 |
| IP identification | 31859 |
| IP packet length | 80 bytes |
| DNS transaction ID | 4232 |
| DNS query type | A |
| Requested domain | example.com |
| DNS payload | 52 bytes |

### Encapsulation Analysis

```text
IPv4 header:    20 bytes
UDP header:      8 bytes
DNS payload:    52 bytes
------------------------
Total:          80 bytes
```

The observed packet size was consistent with a standard 20-byte IPv4 header and an 8-byte UDP header.

### Checksum Observation

Tcpdump reported a bad UDP checksum.

A similar warning had previously been observed during NET-SEC-001 when DNS communication succeeded and transmit checksum offloading was enabled.

Checksum offloading was therefore considered a plausible explanation.

The warning was not treated as proof that the packet was corrupted or that it caused the DNS failure.

### Investigation Finding

The outgoing DNS request was observed at the guest interface, but no corresponding response or ICMP error was captured during the observation window.

This did not establish the exact point at which communication failed.

---

## 18. Stage Twelve — Windows Host Investigation

To determine whether the issue was isolated to Ubuntu or VirtualBox, DNS tests were conducted directly on the Windows host.

### Windows UDP DNS Tests

```cmd
nslookup example.com
nslookup example.com 8.8.8.8
```

### Observed Results

```text
Server: RTK_GW.bbrouter
Address: 192.168.101.1

DNS request timed out.
```

```text
Server: dns.google
Address: 8.8.8.8

DNS request timed out.
```

### Windows TCP DNS Test

```cmd
nslookup -vc example.com 8.8.8.8
```

### Actual Output

```text
Server: dns.google
Address: 8.8.8.8

Non-authoritative answer:
Name: example.com
Addresses:
2606:4700:10::ac42:93f3
2606:4700:10::6814:179a
172.66.147.243
104.20.23.154
```

### Router TCP DNS Test

```cmd
nslookup -vc example.com 192.168.101.1
```

### Actual Output

```text
Server: UnKnown
Address: 192.168.101.1

*** UnKnown can't find example.com: Unspecified error
```

### Analysis

The Windows host exhibited the same general UDP DNS failure while direct TCP DNS communication with Google succeeded.

This made an Ubuntu-specific resolver malfunction or VirtualBox-only failure unlikely as the sole explanation.

The router's failure to answer the TCP query did not independently establish that the router was defective.

---

## 19. Stage Thirteen — HTTPS Connectivity Without Ordinary DNS

To determine whether HTTPS communication was independently affected, I manually supplied a known IP address for the target hostname.

### Command

```bash
curl -4 --http1.1 --noproxy '*' \
--resolve example.com:443:172.66.147.243 \
-I --max-time 15 https://example.com/
```

### Selected Actual Output

```http
HTTP/1.1 200 OK
Date: Wed, 02 Dec 2026 09:02:33 GMT
Content-Type: text/html; charset=utf-8
Connection: keep-alive
Server: cloudflare
allow: GET, HEAD
cf-cache-status: HIT
alt-svc: h3=":443"; ma=86400
```

### Analysis

The `--resolve` option supplied a hostname, destination port and IP address mapping without relying on ordinary DNS resolution.

The HTTPS request succeeded.

This demonstrated that the tested TCP and HTTPS communication path was operational despite the DNS resolution failure.

The command did not explicitly disable TLS certificate verification.

---

## 20. Stage Fourteen — Root Cause Isolation Using an Alternative Network

The Windows laptop was disconnected from its original Wi-Fi network and connected to a mobile hotspot.

The same DNS tests were repeated without deliberately changing the operating systems' DNS configurations.

### Windows Test

```cmd
nslookup example.com 8.8.8.8
```

### Actual Result

```text
Server: dns.google
Address: 8.8.8.8

Non-authoritative answer:
Name: example.com
Addresses:
2606:4700:10::6814:179a
2606:4700:10::ac42:93f3
104.20.23.154
172.66.147.243
```

### Ubuntu Test

```bash
dig @8.8.8.8 example.com A +time=3 +tries=1
```

### Selected Actual Output

```text
status: NOERROR

ANSWER SECTION:
example.com.  300  IN  A  104.20.23.154
example.com.  300  IN  A  172.66.147.243

Query time: 184 msec
SERVER: 8.8.8.8#53(8.8.8.8) (UDP)
WHEN: Wed Dec 02 10:04:04 WAT 2026
```

### Network Comparison

| Test | Original Network | Mobile Hotspot |
|---|---|---|
| Windows UDP DNS | Failed | Successful |
| Ubuntu UDP DNS | Failed | Successful |
| Windows TCP DNS | Successful | Not tested |
| Ubuntu TCP DNS | Successful | Not tested |
| HTTPS with manual resolution | Successful | Not tested |

### Root Cause Assessment

The failure was strongly associated with the original network connection.

The principal changed variable was the network connection, while the physical laptop, operating systems, DNS tools and requested destination remained the same.

However, changing networks can also alter DHCP configuration, routes and network-specific firewall policies.

The exact faulty component was not conclusively identified.

### Leading Hypotheses

- UDP DNS filtering or forwarding failure.
- Router DNS infrastructure malfunction.
- ISP or upstream network restrictions.
- Network-specific host filtering.

### Conclusion

High confidence was established in the association between the original network path and the DNS failure.

Insufficient evidence was available to attribute the failure specifically to the router, ISP or a particular filtering mechanism.

No evidence of a cyberattack was established.

---

## 21. Stage Fifteen — Controlled HTTPS Traffic Capture

Following successful DNS communication on the alternative network, the original HTTPS investigation was resumed.

### Socket Monitoring Command

```bash
sudo watch -n 0.5 'ss -tnp state established'
```

### Packet Capture Command

```bash
sudo tcpdump -i enp0s3 -nn -e 'tcp port 443'
```

### Traffic Generation Command

```bash
curl -4 --http1.1 --noproxy '*' \
--limit-rate 50 \
--max-time 30 \
-o /dev/null \
https://example.com/
```

### Curl Result

```text
100    577   0    577   0    0    47
```

The application downloaded 577 bytes of content.

### Capture Statistics

```text
27 packets captured
27 packets received by filter
0 packets dropped by kernel
```

### Connection Attributes

| Attribute | Value |
|---|---|
| Source IP | 10.0.2.15 |
| Source port | 44356 |
| Destination IP | 172.66.147.243 |
| Destination port | 443 |
| Transport protocol | TCP |
| Application protocol | HTTPS, based on controlled activity |
| Source MAC | 08:00:27:7c:2c:ba |
| Next-hop MAC | 52:54:00:12:35:00 |
| First packet | 10:11:01.500227 |
| Last packet | 10:11:13.617745 |
| Observed duration | 12.117518 seconds |

---

## 22. TCP Three-Way Handshake Analysis

### Packet One — SYN

```text
10:11:01.500227
10.0.2.15.44356 > 172.66.147.243.443:
Flags [S], seq 4014903295, win 64240, length 0
```

### Packet Two — SYN-ACK

```text
10:11:01.702386
172.66.147.243.443 > 10.0.2.15.44356:
Flags [S.], seq 1515328001, ack 4014903296,
win 65535, length 0
```

### Packet Three — ACK

```text
10:11:01.702446
10.0.2.15.44356 > 172.66.147.243.443:
Flags [.], ack 1, win 64240, length 0
```

### Connection Establishment

```text
Client                                  Remote endpoint
10.0.2.15:44356                         172.66.147.243:443

     SYN ------------------------------>
         Seq: 4014903295

         <----------------------- SYN-ACK
         Seq: 1515328001
         Ack: 4014903296

     ACK ------------------------------>
         Absolute Ack: 1515328002
         Relative Ack: 1
```

### Timing Analysis

| Measurement | Duration |
|---|---:|
| SYN to SYN-ACK | 202.159 ms |
| SYN-ACK to ACK | 0.060 ms |
| Total observed handshake | 202.219 ms |

These timings represent observations from the guest capture point.

### TCP Options

The initiating SYN advertised:

```text
mss 1460
sackOK
TS val 224340492
ecr 0
nop
wscale 10
```

The SYN-ACK advertised only MSS 1460.

Window scaling, timestamps and selective acknowledgements were not mutually negotiated in the observed handshake.

---

## 23. TLS and TCP Payload Investigation

Following connection establishment, the client transmitted:

```text
10:11:01.706496
10.0.2.15.44356 > 172.66.147.243.443:
Flags [P.], seq 1:1569, ack 1,
win 64240, length 1568
```

The responding endpoint acknowledged:

```text
ack 1461
ack 1569
```

### Interpretation

The initial client payload was consistent with a TLS ClientHello based on its position immediately after the TCP handshake and the known HTTPS context.

The TLS records were not independently decoded during this capture.

### Segmentation Observation

The outgoing Ethernet frame was reported as 1,622 bytes.

```text
Ethernet header:    14 bytes
IPv4 header:        20 bytes
TCP header:         20 bytes
TCP payload:      1568 bytes
----------------------------
Total:            1622 bytes
```

The observed frame size exceeded the standard 1,500-byte IP MTU.

The subsequent acknowledgement pattern was consistent with segmentation into smaller portions.

TCP Segmentation Offload or a related virtual networking mechanism was considered a plausible explanation.

Actual external wire-level segmentation was not independently captured.

---

## 24. Application Data Versus Network Payload

The TCP sequence numbers indicated the following payload volumes:

| Direction | TCP Payload |
|---|---:|
| Client to remote endpoint | 1769 bytes |
| Remote endpoint to client | 6546 bytes |
| Combined TCP payload | 8315 bytes |
| Downloaded application content | 577 bytes |

The TCP payload volume exceeded the downloaded application content because the connection also carried TLS negotiation, encrypted HTTP headers and other protocol messages.

These totals exclude Ethernet, IP and TCP headers.

### Security Relevance

Observed network traffic volume should not automatically be interpreted as the volume of files transferred.

This distinction is particularly important when investigating suspected data exfiltration.

---

## 25. TCP Connection Termination

### Selected Actual Output

```text
10:11:13.359623
Client > Remote:
Flags [F.], seq 1770, ack 6547

10:11:13.360511
Remote > Client:
Flags [.], ack 1771

10:11:13.617705
Remote > Client:
Flags [F.], seq 6547, ack 1771

10:11:13.617745
Client > Remote:
Flags [.], ack 6548
```

### Termination Sequence

```text
Client                                  Remote endpoint

     FIN, ACK ------------------------->

         <--------------------------- ACK

         <---------------------- FIN, ACK

     ACK ------------------------------>
```

### Analysis

The connection underwent graceful TCP termination.

The client initiated closure, and both sides acknowledged the termination sequence.

A FIN consumes one sequence number despite carrying no application payload.

No TCP reset was observed in the submitted capture.

---

## 26. Stage Sixteen — Persistent Socket Evidence and Process Attribution

The initial watch-based monitoring did not preserve the established socket information.

To retain process evidence, a persistent socket-monitoring loop was used.

### Monitoring Command

```bash
cd ~/security-labs/day15-network-triage

sudo -v

while true; do
    date -Is
    sudo ss -tnp state established '( dport = :443 )'
    sleep 0.5
done | tee https-socket-evidence.txt
```

### Evidence Extraction

```bash
grep 'curl' https-socket-evidence.txt | sort -u
```

### Actual Output

```text
0  0  10.0.2.15:45302  104.20.23.154:443
users:(("curl",pid=10281,fd=5))
```

### Process Attribution

| Attribute | Observed Value |
|---|---|
| Connection state | Established |
| Receive queue | 0 |
| Send queue | 0 |
| Source IP | 10.0.2.15 |
| Source port | 45302 |
| Destination IP | 104.20.23.154 |
| Destination port | 443 |
| Process | curl |
| PID | 10281 |
| File descriptor | 5 |

### Process-to-Network Relationship

```text
curl
PID: 10281
    |
    +-- File descriptor: 5
            |
            +-- Established TCP socket
                    |
                    +-- 10.0.2.15:45302
                    |
                    +-- 104.20.23.154:443
```

### Evidence Separation

| Attribute | First HTTPS Session | Second HTTPS Session |
|---|---|---|
| Source port | 44356 | 45302 |
| Destination IP | 172.66.147.243 | 104.20.23.154 |
| Destination port | 443 | 443 |
| Packet capture | Available as terminal output | Not submitted |
| Process PID | Not captured | 10281 |
| File descriptor | Not captured | 5 |

Both destination addresses had previously been returned during DNS resolution of example.com.

The two sessions were documented separately because their source ports and destination addresses differed.

The second session established process attribution, but direct packet-to-process correlation for that exact session was not independently demonstrated.

---

## 27. Stage Seventeen — CUPS Socket Inode Investigation

### Initial File Descriptor Inspection

```bash
sudo ls -l /proc/1183/fd/6 /proc/1183/fd/7
```

### Initial Results

```text
/proc/1183/fd/6 -> socket:[15560]
/proc/1183/fd/7 -> socket:[15561]
```

During subsequent verification, the CUPS process identity and socket inodes had changed.

### Extended Socket Inspection

```bash
sudo ss -tlnpe | grep ':631'
```

### Selected Actual Output

```text
LISTEN 0 4096 127.0.0.1:631 0.0.0.0:*
users:(("cupsd",pid=7411,fd=7))
ino:45569 sk:e
cgroup:/system.slice/system-cups.slice/cups.service

LISTEN 0 4096 [::1]:631 [::]:*
users:(("cupsd",pid=7411,fd=6))
ino:45568 sk:f
cgroup:/system.slice/system-cups.slice/cups.service
v6only:1
```

### Comparison

| Attribute | Previous | Current |
|---|---:|---:|
| PID | 1183 | 7411 |
| IPv4 FD | 7 | 7 |
| IPv6 FD | 6 | 6 |
| IPv4 socket inode | 15561 | 45569 |
| IPv6 socket inode | 15560 | 45568 |
| Listening port | 631 | 631 |
| Listening scope | Loopback | Loopback |

### Investigation Question

Did the change in process identity and socket objects indicate suspicious activity or ordinary service lifecycle behaviour?

---

## 28. Stage Eighteen — CUPS Process and Service Lifecycle Investigation

### Process Verification

```bash
ps -p 7411 -o pid,ppid,user,lstart,args
```

### Actual Output

```text
PID    PPID USER STARTED                     COMMAND
7411      1 root Wed Dec 2 08:05:28 2026     /usr/sbin/cupsd -l
```

### Current File Descriptor Verification

```bash
sudo ls -l /proc/7411/fd/6 /proc/7411/fd/7
```

### Actual Output

```text
/proc/7411/fd/6 -> socket:[45568]
/proc/7411/fd/7 -> socket:[45569]
```

The inode values matched the extended socket enumeration.

### Verified Correlation

```text
cupsd (PID 7411)
    |
    +-- FD 6
    |     |
    |     +-- socket:[45568]
    |             |
    |             +-- [::1]:631
    |
    +-- FD 7
          |
          +-- socket:[45569]
                  |
                  +-- 127.0.0.1:631
```

### Service Journal Investigation

```bash
sudo journalctl -u cups.service --since "24 hours ago" --no-pager
```

### Actual Journal Events

```text
Dec 01 21:11:55 systemd[1]: Starting cups.service - CUPS Scheduler...
Dec 01 21:11:59 systemd[1]: Started cups.service - CUPS Scheduler.
Dec 02 08:05:29 systemd[1]: Stopping cups.service - CUPS Scheduler...
Dec 02 08:05:29 systemd[1]: cups.service: Deactivated successfully.
Dec 02 08:05:29 systemd[1]: Stopped cups.service - CUPS Scheduler.
Dec 02 08:05:29 systemd[1]: Starting cups.service - CUPS Scheduler...
Dec 02 08:05:29 systemd[1]: Started cups.service - CUPS Scheduler.
```

The hostname has been omitted from this reproduced journal excerpt.

### Service Timeline

| Date and Time | Event |
|---|---|
| 1 Dec, 21:11:55 | Initial CUPS startup initiated |
| 1 Dec, 21:11:59 | CUPS successfully started |
| 2 Dec, 08:05:28 | Current process start time reported by ps |
| 2 Dec, 08:05:29 | Service stopping recorded |
| 2 Dec, 08:05:29 | Service deactivated successfully |
| 2 Dec, 08:05:29 | Service stopped |
| 2 Dec, 08:05:29 | Service started again |

### Investigation Conclusion

The service journal established an orderly stop-and-start cycle, providing a reasonable explanation for the observed PID and socket inode changes.

The one-second difference between the process start time and service journal timestamp was retained without artificial reconciliation.

The exact trigger responsible for the service restart was not investigated further.

No evidence of compromise was established from the submitted service records.

### Security Lesson

A changed PID or socket inode does not independently indicate malicious activity.

Process identity, socket information and historical service logs must be correlated before classifying an anomaly.

---

## 29. Consolidated Security Findings

| Finding ID | Observation | Classification | Status |
|---|---|---|---|
| SOC-004-F001 | Expected executable paths and package ownership | Informational | Reviewed |
| SOC-004-F002 | Avahi wildcard UDP listeners | Exposure review | Review recommended |
| SOC-004-F003 | NetworkManager DHCP socket | Expected activity | Closed |
| SOC-004-F004 | Gateway MAC consistent with baseline | Expected activity | Closed |
| SOC-004-F005 | SSH socket remains disabled | Security control verified | Closed |
| SOC-004-F006 | UDP socket count discrepancy | Observation limitation | Unresolved |
| SOC-004-F007 | UDP DNS failure associated with original network | Operational anomaly | Network association isolated |
| SOC-004-F008 | Controlled outbound HTTPS communication | Benign laboratory activity | Closed with correlation limitation |
| SOC-004-F009 | CUPS PID and socket inode changes | Informational service lifecycle event | Closed |

No confirmed security incident was identified during the investigation.

---

## 30. Investigation Metrics

| Metric | Result |
|---|---:|
| Initial listening socket entries | 10 |
| Executable package ownership records verified | 4 |
| Chronyd parent process identified | 1 |
| Current CUPS socket inode mappings verified | 2 |
| Initial direct UDP DNS tests failed | 4 |
| Successful Ubuntu TCP DNS query time | 95 ms |
| Successful hotspot UDP DNS query time | 184 ms |
| DNS packets captured during failure | 1 |
| Corresponding DNS responses captured | 0 |
| HTTPS packets captured | 27 |
| HTTPS capture kernel drops | 0 |
| Downloaded application content | 577 bytes |
| Combined HTTPS TCP payload | 8315 bytes |
| HTTPS connection duration | 12.117518 seconds |
| Established HTTPS processes attributed | 1 |
| Confirmed security incidents | 0 |

---

## 31. Evidence Register

| Evidence ID | Description | Availability |
|---|---|---|
| SOC-004-E001 | Initial TCP and UDP socket enumeration | Terminal output |
| SOC-004-E002 | Process identity and executable paths | Terminal output |
| SOC-004-E003 | Gateway neighbour baseline comparison | Terminal output |
| SOC-004-E004 | Chronyd process hierarchy | Terminal output |
| SOC-004-E005 | Package ownership verification | Terminal output |
| SOC-004-E006 | SSH service configuration verification | Terminal output |
| SOC-004-E007 | DNS configuration and connectivity tests | Terminal output |
| SOC-004-E008 | TCP and UDP DNS comparative results | Terminal output |
| SOC-004-E009 | Failed DNS packet capture | Terminal output |
| SOC-004-E010 | Windows DNS diagnostic results | Terminal output |
| SOC-004-E011 | HTTPS manual resolution result | Terminal output |
| SOC-004-E012 | Alternative network DNS test | Terminal output |
| SOC-004-E013 | Controlled HTTPS packet capture | Terminal output |
| SOC-004-E014 | Persistent HTTPS socket evidence | https-socket-evidence.txt |
| SOC-004-E015 | CUPS socket inode correlation | Terminal output |
| SOC-004-E016 | CUPS service lifecycle journal | Terminal output |

The evidence register distinguishes terminal observations from independently preserved evidence files.

No PCAP file was confirmed as preserved during this laboratory.

---

## 32. Evidence Integrity

The persistent socket evidence file should be preserved and hashed before publication.

### Recommended Preservation Commands

```bash
cd ~/security-labs/day15-network-triage

mkdir -p evidence

cp -p https-socket-evidence.txt evidence/

sha256sum evidence/https-socket-evidence.txt \
> evidence/SHA256SUMS.txt

sha256sum -c evidence/SHA256SUMS.txt
```

These are evidence preservation instructions. Their execution and resulting SHA-256 hash have not yet been verified.

A SHA-256 hash provides a reference for detecting subsequent file modifications.

It does not independently establish the authenticity or accuracy of the original evidence.

---

## 33. Knowledge Assessment

| Assessment | Score | Percentage |
|---|---:|---:|
| Knowledge retention | 33/40 | 82.5% |
| Process and network investigation | 48/50 | 96% |
| Independent validation | 25/25 | 100% |
| Combined assessment | 106/115 | 92.17% |

### Areas Demonstrated

- ARP and next-hop MAC addressing.
- Local and remote network communication.
- TCP and UDP socket behaviour.
- Process identity and parent-child relationships.
- File descriptor and socket inode relationships.
- Security event interpretation.
- Evidence preservation principles.
- Network and process investigation methodology.

### Areas Requiring Continued Reinforcement

- Hashing versus encryption.
- Digital signatures and authenticity.
- Independent executable integrity verification.
- Exact-session packet-to-process correlation.
- Persistent network evidence collection.

---

## 34. MITRE ATT&CK Awareness

The following techniques are relevant to understanding why process and network investigation is important.

| Technique | ID | Relevance |
|---|---|---|
| Masquerading | T1036 | Malicious processes may imitate legitimate applications |
| Process Injection | T1055 | Legitimate processes may contain injected code |
| Application Layer Protocol: Web Protocols | T1071.001 | HTTPS may be abused for command-and-control |
| Application Layer Protocol: DNS | T1071.004 | DNS may be abused for command-and-control |
| Exfiltration Over C2 Channel | T1041 | Network connections may carry unauthorised data transfers |

These mappings provide defensive investigation context only.

None of these attack techniques was demonstrated or confirmed during this laboratory.

---

## 35. Investigation Limitations

1. The exact component responsible for the original UDP DNS failure was not identified.

2. The router and ISP were not independently investigated at their respective network interfaces.

3. Network switching may have changed DHCP, routing and host firewall configurations.

4. The observed UDP checksum warning was not independently verified at an external capture point.

5. Actual wire-level TCP segmentation was not captured.

6. The first HTTPS packet capture and second HTTPS socket observation represented different sessions.

7. No matching packet capture was submitted for the HTTPS session associated with PID 10281.

8. No preserved PCAP file was confirmed.

9. Package ownership was verified, but executable integrity was not independently established.

10. The trigger responsible for the CUPS service restart remained unidentified.

11. The UDP socket count discrepancy was not conclusively resolved.

12. No evidence file hash had been generated or verified at the time of documentation.

These limitations were retained to prevent unsupported investigative conclusions.

---

## 36. Lessons Learned

This laboratory reinforced the importance of systematic investigation rather than assumption-based troubleshooting.

I learned that successful ICMP connectivity does not guarantee successful DNS communication and that TCP and UDP can exhibit different behaviour even when communicating with the same destination IP address and port number.

The DNS investigation demonstrated how cross-platform testing and changing a controlled variable can help isolate a network problem without immediately modifying system configurations.

The HTTPS investigation strengthened my understanding of TCP sequence numbers, acknowledgements, connection establishment, segmentation and graceful connection termination.

I also learned how to identify a process responsible for an established network connection using Linux socket information.

The CUPS investigation demonstrated that changes in process IDs and socket inodes may result from ordinary service lifecycle events. Correlating process information, file descriptors, socket records and service logs helped establish a reasonable explanation for the observed changes.

Most importantly, I learned that an unusual observation is not automatically a security incident. A professional investigation requires evidence, context, alternative explanations and clearly documented limitations.

---

## 37. Skills Developed

### Networking

- TCP/IP communication analysis
- DNS troubleshooting
- TCP and UDP protocol comparison
- ARP and next-hop identification
- Routing investigation
- TCP sequence and acknowledgement analysis
- HTTPS connectivity testing
- Network fault isolation

### Linux Administration

- Process enumeration
- Process hierarchy investigation
- Service account identification
- Package ownership verification
- File descriptor inspection
- Socket inode correlation
- Systemd service lifecycle investigation
- Journal analysis

### SOC Analysis

- Security event triage
- Network activity attribution
- Evidence correlation
- Anomaly classification
- Root cause isolation
- Baseline comparison
- Investigation timeline reconstruction
- Evidence-based reporting

### Security Automation

- Bash monitoring loops
- Periodic socket collection
- Persistent evidence recording
- Output filtering
- Duplicate removal

---

## 38. References

- Linux manual pages: `man ss`, `man ps`, `man tcpdump`, `man ip`, `man journalctl`
- curl documentation: https://curl.se/docs/manpage.html
- RFC 1035 — Domain Names: Implementation and Specification
- RFC 7766 — DNS Transport over TCP
- RFC 9293 — Transmission Control Protocol
- RFC 8446 — TLS 1.3
- MITRE ATT&CK: https://attack.mitre.org/
- Previous laboratory: NET-SEC-001 — Network Traffic Analysis
- Previous laboratory: NET-SEC-002 — ARP and Routing Investigation

---

## 39. Final Conclusion

SOC-004 combined Linux process investigation, network security analysis, DNS troubleshooting, packet inspection and service lifecycle reconstruction into an integrated practical investigation.

The laboratory successfully identified expected listening services, verified process relationships and package ownership, established a network-associated DNS communication failure, captured a complete HTTPS TCP connection lifecycle and attributed a separate established HTTPS connection to its responsible process.

The investigation also established that the observed CUPS process and socket changes were consistent with a successful service stop-and-start cycle.

No confirmed cyberattack or security compromise was identified.

The laboratory was concluded with documented evidence limitations and unresolved operational questions.

---

**Learning Programme:** Cybersecurity & DevSecOps Mastery

**Focus Areas:** SOC Analysis | Digital Investigations | Networking | Linux | Security Automation | Cloud Security

**Next Laboratory:** Day 16 — Python Functions, Data Structures, Security Log Analysis and Hashing
