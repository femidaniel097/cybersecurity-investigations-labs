# NET-SEC-002 — ARP, MAC Addressing and Network Routing Investigation

## 1. Laboratory Overview

| Attribute | Details |
|---|---|
| Laboratory ID | NET-SEC-002 |
| Date | 30 November 2026 |
| Programme | Cybersecurity & DevSecOps Mastery |
| Learning Day | Day 14 — Week 3 |
| Category | Network Security |
| Environment | Ubuntu Linux — VirtualBox |
| Network Mode | NAT |
| Methodology | Understand, Predict, Execute, Explain and Retain |
| Status | Core practical completed; follow-up integrity experiment pending |

## 2. Objective

The objective of this laboratory was to investigate how Address Resolution Protocol (ARP), Ethernet addressing, IPv4 addressing and routing interact during local and remote network communication.

This laboratory builds upon NET-SEC-001, where I investigated packet encapsulation, TCP, UDP, DNS, HTTP, HTTPS and network evidence integrity.

A particular focus was correcting my misconception that communication with a remote IP address requires the MAC address of the remote destination.

The laboratory also introduced defensive ARP monitoring, network security baselining and investigative reasoning.

## 3. Learning Objectives

- Understand the purpose and operation of ARP.
- Identify local and remote network destinations.
- Interpret Linux routing tables.
- Investigate IPv4 and IPv6 neighbour entries.
- Capture ARP requests and replies.
- Examine Ethernet and IPv4 headers.
- Understand next-hop delivery.
- Investigate potential ARP spoofing indicators.
- Establish a timestamped network security baseline.
- Generate a SHA-256 digest for evidence integrity.

## 4. Tools and Technologies

| Tool | Purpose |
|---|---|
| Ubuntu Linux | Laboratory operating system |
| Oracle VirtualBox | Virtualisation environment |
| iproute2 | Interface, routing and neighbour investigation |
| tcpdump | Network packet capture |
| ping | ICMP connectivity verification |
| Bash | Command execution and evidence collection |
| /proc/net/arp | Kernel IPv4 ARP cache information |
| sha256sum | Evidence hashing and integrity verification |
| journalctl | Proposed system log investigation |

## 5. Laboratory Workspace

The following workspace was prepared for the investigation:

```bash
mkdir -p ~/security-labs/day14-arp-routing
cd ~/security-labs/day14-arp-routing
```

Workspace:

```text
/home/dansom/security-labs/day14-arp-routing
```

## 6. Network Interface Investigation

### Command

```bash
ip -br addr
```

### Observed Output

```text
lo       UNKNOWN   127.0.0.1/8 ::1/128
enp0s3   UP        10.0.2.15/24
                   fd17:625c:f037:2:a00:27ff:fe7c:2cba/64
                   fe80::a00:27ff:fe7c:2cba/64
```

Output formatting has been adjusted for readability.

### Findings

The primary network interface was `enp0s3`, which was active and configured with IPv4 and IPv6 addresses.

| Attribute | Observed Value |
|---|---|
| Interface | enp0s3 |
| IPv4 address | 10.0.2.15 |
| Prefix length | /24 |
| Subnet mask | 255.255.255.0 |
| Network address | 10.0.2.0 |
| Broadcast address | 10.0.2.255 |
| IPv6 unique local address | fd17:625c:f037:2:a00:27ff:fe7c:2cba/64 |
| IPv6 link-local address | fe80::a00:27ff:fe7c:2cba/64 |

The loopback interface was also present, supporting internal host communication.

## 7. Ethernet Interface Investigation

### Command

```bash
ip link show enp0s3
```

### Observed Output

```text
2: enp0s3: <BROADCAST,MULTICAST,UP,LOWER_UP>
mtu 1500 qdisc fq_codel state UP mode DEFAULT
group default qlen 1000

link/ether 08:00:27:7c:2c:ba
brd ff:ff:ff:ff:ff:ff
```

### Interpretation

| Parameter | Meaning |
|---|---|
| BROADCAST | Interface supports broadcast communication |
| MULTICAST | Interface supports multicast communication |
| UP | Interface is administratively enabled |
| LOWER_UP | Lower-layer connectivity is available |
| MTU 1500 | Maximum standard Ethernet IP packet size |
| fq_codel | Active queue management discipline |
| qlen 1000 | Configured transmit queue length |
| link/ether | Ethernet link-layer address |
| brd | Ethernet broadcast address |

The virtual machine's MAC address was identified as:

```text
08:00:27:7c:2c:ba
```

This represents the virtual interface's configured link-layer identity, not necessarily the physical network adapter of the Windows host.

## 8. Routing Table Investigation

### Command

```bash
ip route
```

### Observed Output

```text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100

10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
```

### Default Route

The default route directs traffic through `10.0.2.2` whenever no more specific applicable route exists.

### Directly Connected Route

The route for `10.0.2.0/24` indicates that addresses belonging to this network are directly reachable through `enp0s3`.

### Routing Principles

Linux uses the longest matching network prefix when selecting a route within the applicable routing table.

For example:

| Destination | Selected Route | Next Hop |
|---|---|---|
| 10.0.2.20 | 10.0.2.0/24 | Destination itself |
| 8.8.8.8 | Default route | 10.0.2.2 |
| 1.1.1.1 | Default route | 10.0.2.2 |
| 192.168.101.1 | Default route | 10.0.2.2 |

These are routing decisions based on the observed configuration, not confirmation that every destination is reachable.

## 9. Independent Route Lookup

### Command

```bash
ip route get 8.8.8.8
```

### Observed Output

```text
8.8.8.8 via 10.0.2.2 dev enp0s3 src 10.0.2.15 uid 1000
    cache
```

### Interpretation

The kernel selected the following route parameters:

- Destination: 8.8.8.8
- Next-hop gateway: 10.0.2.2
- Outgoing interface: enp0s3
- Source IPv4 address: 10.0.2.15
- Associated user ID: 1000

This established that communication with the external destination would require local delivery to the virtual gateway.

The route lookup itself did not establish remote connectivity.

## 10. Neighbour Table Investigation

### Command

```bash
ip neigh show
```

### Observed Output

```text
10.0.2.2 dev enp0s3 lladdr 52:54:00:12:35:00 REACHABLE

fe80::2 dev enp0s3 lladdr 52:54:00:12:35:00 router STALE

fd17:625c:f037:2::3 dev enp0s3 lladdr 52:54:00:12:35:00 router STALE
```

### Findings

Three neighbour entries were identified.

| Address | Protocol | MAC Address | State |
|---|---|---|---|
| 10.0.2.2 | IPv4 | 52:54:00:12:35:00 | REACHABLE |
| fe80::2 | IPv6 | 52:54:00:12:35:00 | STALE |
| fd17:625c:f037:2::3 | IPv6 | 52:54:00:12:35:00 | STALE |

The observed gateway MAC address was:

```text
52:54:00:12:35:00
```

Multiple IP addresses can share the same link-layer address. These entries are consistent with the virtual networking environment exposing multiple addresses through a common link-layer identity.

IPv4 uses ARP for address resolution, whereas IPv6 uses Neighbour Discovery Protocol (NDP).

### Neighbour States

| State | Description |
|---|---|
| INCOMPLETE | Address resolution has not finished |
| REACHABLE | Reachability was recently confirmed |
| STALE | Mapping exists without recent reachability confirmation |
| DELAY | Active verification is temporarily deferred |
| PROBE | Reachability is being actively investigated |
| FAILED | Resolution or verification failed |
| PERMANENT | Administratively maintained entry |

A STALE entry does not automatically indicate a network malfunction or security incident.

## 11. Address Resolution Protocol

ARP enables an IPv4 host to discover the link-layer address required for communication with an on-link destination or next-hop router.

Important characteristics include:

| Property | Description |
|---|---|
| Protocol | Address Resolution Protocol |
| EtherType | 0x0806 |
| Request opcode | 1 |
| Reply opcode | 2 |
| Standard Ethernet/IPv4 ARP message | 28 bytes |
| Transport layer ports | None |
| Normal initial request | Broadcast |
| Normal solicited reply | Unicast |

An initial ARP request is normally broadcast because the sender does not know the target MAC address.

The responding device can normally reply using unicast because the requesting device's MAC address is already available in the request.

## 12. Live ARP Traffic Capture

### Terminal 1 — Packet Capture

```bash
sudo tcpdump -i enp0s3 -nn -e -c 2 arp
```

### Command Breakdown

| Option | Purpose |
|---|---|
| -i enp0s3 | Select the network interface |
| -nn | Disable address and port name resolution |
| -e | Display Ethernet headers |
| -c 2 | Stop after two matching packets |
| arp | Restrict capture to ARP traffic |

### Terminal 2 — Traffic Generation

The following targeted neighbour-cache deletion was prescribed to trigger fresh address resolution:

```bash
sudo ip neigh del 10.0.2.2 dev enp0s3
```

The execution of the deletion command was not included in the submitted terminal transcript; its completion was not independently verified.

The following connectivity test was confirmed:

```bash
ping -c 1 10.0.2.2
```

### Actual Packet Capture

```text
21:05:03.739660 08:00:27:7c:2c:ba > ff:ff:ff:ff:ff:ff,
ethertype ARP (0x0806), length 42:
Request who-has 10.0.2.2 tell 10.0.2.15, length 28

21:05:03.741021 52:54:00:12:35:00 > 08:00:27:7c:2c:ba,
ethertype ARP (0x0806), length 64:
Reply 10.0.2.2 is-at 52:54:00:12:35:00, length 50

2 packets captured
2 packets received by filter
0 packets dropped by kernel
```

Packet lines have been wrapped for readability.

## 13. ARP Request and Reply Analysis

### Packet 1 — ARP Request

| Field | Observed Value |
|---|---|
| Timestamp | 21:05:03.739660 |
| Source MAC | 08:00:27:7c:2c:ba |
| Destination MAC | ff:ff:ff:ff:ff:ff |
| Sender IPv4 | 10.0.2.15 |
| Target IPv4 | 10.0.2.2 |
| EtherType | 0x0806 |
| Captured frame length | 42 bytes |

The virtual machine broadcast a request seeking the MAC address associated with its default gateway.

### Packet 2 — ARP Reply

| Field | Observed Value |
|---|---|
| Timestamp | 21:05:03.741021 |
| Source MAC | 52:54:00:12:35:00 |
| Destination MAC | 08:00:27:7c:2c:ba |
| Advertised IPv4 | 10.0.2.2 |
| Advertised MAC | 52:54:00:12:35:00 |
| Captured frame length | 64 bytes |

The responding endpoint advertised the MAC address associated with the requested gateway IP.

### Communication Flow

```text
Ubuntu VM                        Virtual Gateway
10.0.2.15                        10.0.2.2

    |                                  |
    |---- ARP Broadcast Request ------>|
    |     Who has 10.0.2.2?            |
    |                                  |
    |<------ ARP Unicast Reply --------|
    |     52:54:00:12:35:00            |
    |                                  |
    | Store neighbour mapping          |
```

### Packet Size Analysis

The captured ARP request consisted of:

```text
Ethernet header: 14 bytes
ARP message:     28 bytes
Total:           42 bytes
```

The reply was captured at 64 bytes, containing 22 additional bytes beyond the standard Ethernet header and ARP message.

Ethernet padding and virtual interface capture behaviour are possible explanations. Raw hexadecimal inspection was not performed, so the exact composition of these additional bytes was not established.

### Timing Analysis

```text
Request: 21:05:03.739660
Reply:   21:05:03.741021
```

Observed ARP request–reply interval:

```text
1.361 milliseconds
```

## 14. Local Gateway Connectivity Verification

### Command

```bash
ping -c 1 10.0.2.2
```

### Observed Output

```text
PING 10.0.2.2 (10.0.2.2) 56(84) bytes of data.

64 bytes from 10.0.2.2: icmp_seq=1 ttl=64 time=3.00 ms

1 packets transmitted, 1 received, 0% packet loss

rtt min/avg/max/mdev =
2.999/2.999/2.999/0.000 ms
```

### Results

| Metric | Value |
|---|---|
| Packets transmitted | 1 |
| Packets received | 1 |
| Packet loss | 0% |
| Round-trip time | 2.999 ms |
| Received TTL | 64 |

The successful ICMP exchange confirmed connectivity with the virtual gateway during this test.

### Updated Neighbour Table

```text
10.0.2.2 dev enp0s3 lladdr 52:54:00:12:35:00 STALE
```

The gateway mapping remained consistent with the original observation.

Its state had changed from REACHABLE to STALE, which is compatible with normal neighbour-cache management.

## 15. Remote Destination Packet Investigation

This experiment investigated the relationship between Ethernet addressing and IPv4 addressing during remote network communication.

### Terminal 1

```bash
sudo tcpdump -i enp0s3 -nn -e -c 2 'icmp and host 8.8.8.8'
```

### Terminal 2

```bash
ping -c 1 -W 3 8.8.8.8
```

### Actual Packet Capture

```text
21:26:08.026458
08:00:27:7c:2c:ba > 52:54:00:12:35:00,
ethertype IPv4 (0x0800), length 98:
10.0.2.15 > 8.8.8.8:
ICMP echo request, id 35527, seq 1, length 64

21:26:08.064014
52:54:00:12:35:00 > 08:00:27:7c:2c:ba,
ethertype IPv4 (0x0800), length 98:
8.8.8.8 > 10.0.2.15:
ICMP echo reply, id 35527, seq 1, length 64

2 packets captured
2 packets received by filter
0 packets dropped by kernel
```

## 16. Ethernet and IPv4 Header Analysis

| Field | Outgoing Request | Incoming Reply |
|---|---|---|
| Source MAC | 08:00:27:7c:2c:ba | 52:54:00:12:35:00 |
| Destination MAC | 52:54:00:12:35:00 | 08:00:27:7c:2c:ba |
| Source IPv4 | 10.0.2.15 | 8.8.8.8 |
| Destination IPv4 | 8.8.8.8 | 10.0.2.15 |
| ICMP message | Echo request | Echo reply |
| Identifier | 35527 | 35527 |
| Sequence | 1 | 1 |
| Frame length | 98 bytes | 98 bytes |

### Key Finding

The destination MAC address of the outgoing packet belonged to the local gateway, while the destination IP address belonged to the remote endpoint.

This corrected my earlier misconception that the MAC address of the remote endpoint was required.

The actual captured communication demonstrated the following sequence:

```text
Destination IP selected
          |
          v
Routing table consulted
          |
          v
Next-hop gateway identified
          |
          v
Gateway MAC obtained from neighbour cache
or discovered through ARP
          |
          v
IPv4 packet encapsulated in Ethernet frame
          |
          v
Frame delivered to local gateway
```

Ethernet addresses facilitate local link delivery. IP addresses facilitate logical addressing and routing across networks.

At subsequent routed Ethernet hops, new link-layer headers are normally constructed.

Because this laboratory uses NAT, the source IP may be translated beyond the VM's virtual interface. External packet headers were not captured.

## 17. Packet Encapsulation Analysis

The captured ICMP frames were 98 bytes each.

Their lengths are consistent with the following standard encapsulation:

| Component | Size |
|---|---:|
| Ethernet header | 14 bytes |
| IPv4 header | 20 bytes |
| ICMP header | 8 bytes |
| ICMP payload | 56 bytes |
| Total | 98 bytes |

```text
+--------------------+
| Ethernet Header    | 14 bytes
+--------------------+
| IPv4 Header        | 20 bytes
+--------------------+
| ICMP Header        |  8 bytes
+--------------------+
| ICMP Payload       | 56 bytes
+--------------------+
Total: 98 bytes
```

There was no TCP or UDP header because ICMP operates directly over IP.

The individual header lengths were inferred from the reported frame and ICMP lengths rather than independently decoded from a saved packet file.

## 18. Remote Connectivity and Latency Analysis

### Observed Ping Output

```text
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.

64 bytes from 8.8.8.8:
icmp_seq=1 ttl=113 time=37.6 ms

1 packets transmitted, 1 received, 0% packet loss

rtt min/avg/max/mdev =
37.603/37.603/37.603/0.000 ms
```

### Comparative Results

| Metric | Observed Value |
|---|---:|
| ARP request–reply interval | 1.361 ms |
| Local gateway ping RTT | 2.999 ms |
| Remote endpoint ping RTT | 37.603 ms |
| Captured remote ICMP interval | 37.556 ms |
| Remote packet loss | 0% |
| Remote received TTL | 113 |

These results represent individual measurements and should not be interpreted as comprehensive network performance benchmarks.

The received TTL was 113. The number of forwarding hops cannot be conclusively determined without knowing the original TTL and relevant forwarding behaviour.

## 19. Post-Communication Neighbour Investigation

### Command

```bash
ip neigh show
```

### Observed Output

```text
10.0.2.2 dev enp0s3 lladdr 52:54:00:12:35:00 REACHABLE

fe80::2 dev enp0s3 lladdr 52:54:00:12:35:00 router STALE

fd17:625c:f037:2::3 dev enp0s3 lladdr 52:54:00:12:35:00 router STALE
```

### Findings

The gateway entry returned to REACHABLE.

The remote destination, `8.8.8.8`, was absent from the neighbour table.

This supported the conclusion that the virtual machine used the gateway's link-layer mapping for remote communication rather than performing direct ARP resolution for the remote destination.

## 20. ARP Security Investigation

ARP does not inherently authenticate IP-to-MAC ownership claims.

A malicious device on a shared local network may advertise incorrect neighbour mappings, potentially resulting in:

- Traffic interception.
- Man-in-the-middle attacks.
- Traffic redirection.
- Denial of service.
- Exposure of unencrypted communications.

No ARP spoofing attack was conducted or observed during this laboratory.

The practical focused on defensive investigation and baseline establishment.

### Hypothetical Security Scenario

Original observed mapping:

```text
10.0.2.2 → 52:54:00:12:35:00
```

Unexpected hypothetical mapping:

```text
10.0.2.2 → aa:bb:cc:dd:ee:ff
```

The gateway IP remains unchanged, while its associated MAC address changes.

This represents a potential network anomaly requiring investigation.

It does not automatically establish a confirmed security incident.

### Possible Legitimate Explanations

- Router replacement.
- Network interface replacement.
- Authorised MAC address modification.
- Gateway failover.
- Virtual networking reconfiguration.
- Authorised IP address reassignment.

Deleting an ARP cache entry alone does not normally cause the legitimate gateway's MAC address to change.

## 21. Proposed SOC Investigation Methodology

If an unexpected gateway MAC address is detected, the following investigative procedures can be considered.

| Step | Evidence Source | Purpose |
|---|---|---|
| 1 | ip neigh show | Identify the current mapping |
| 2 | Historical baseline | Establish the previously observed mapping |
| 3 | ip route | Identify routing configuration changes |
| 4 | tcpdump | Examine ARP ownership claims |
| 5 | ip link | Examine local interface information |
| 6 | journalctl | Investigate relevant configuration events |
| 7 | Router or hypervisor configuration | Validate gateway identity independently |
| 8 | Administrative change records | Determine whether changes were authorised |

Illustrative investigative commands:

```bash
date -Is

ip neigh show

ip route

ip link show enp0s3

sudo tcpdump -i enp0s3 -nn -e arp

sudo journalctl --since "1 hour ago" --no-pager
```

These commands constitute a proposed incident investigation workflow. They were not all executed against an actual suspicious event during this laboratory.

A proper security investigation should distinguish observations, hypotheses, corroborated evidence and conclusions.

## 22. Network Security Baseline Collection

A timestamped baseline was established to support future comparison of network configurations.

### Baseline Collection Workflow

```bash
{
    date -Is
    ip -br addr
    ip route
    ip -4 neigh show dev enp0s3
    cat /proc/net/arp
} > arp-baseline.txt
```

The grouped Bash command redirects the combined standard output into a single evidence file.

### Evidence Examination

```bash
cat arp-baseline.txt
```

### Actual Baseline Output

```text
2026-11-30T21:44:44+01:00

lo       UNKNOWN   127.0.0.1/8 ::1/128

enp0s3   UP        10.0.2.15/24
                   fd17:625c:f037:2:a00:27ff:fe7c:2cba/64
                   fe80::a00:27ff:fe7c:2cba/64

default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100

10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100

10.0.2.2 lladdr 52:54:00:12:35:00 REACHABLE

IP address    HW type Flags HW address         Mask Device
10.0.2.2      0x1     0x2   52:54:00:12:35:00  *    enp0s3
```

The output has been reformatted for documentation. It must not be used as a byte-for-byte replacement for the original evidence file.

### ARP Table Interpretation

| Field | Value | Interpretation |
|---|---|---|
| IP address | 10.0.2.2 | Gateway IPv4 address |
| HW type | 0x1 | Ethernet |
| Flags | 0x2 | Completed address mapping |
| HW address | 52:54:00:12:35:00 | Associated MAC address |
| Mask | * | No specific mask displayed |
| Device | enp0s3 | Associated interface |

The ARP cache and IPv4 neighbour table contained consistent gateway mappings.

## 23. Digital Evidence and SHA-256 Hashing

### Evidence Register

| Attribute | Details |
|---|---|
| Evidence ID | NET-SEC-002-E001 |
| File | arp-baseline.txt |
| Evidence type | Network configuration baseline |
| Collection timestamp | 2026-11-30T21:44:44+01:00 |
| Collection environment | Ubuntu VirtualBox |
| Hash algorithm | SHA-256 |
| Hash generated | Confirmed |
| Subsequent hash verification | Pending |

### Hash Generation

```bash
sha256sum arp-baseline.txt
```

### Actual Output

```text
c07ab6d4c98792d4f124153758b1d9ab6801ce3a77126df5a173416199dd502a  arp-baseline.txt
```

SHA-256 generates a 256-bit digest, conventionally represented by 64 hexadecimal characters.

Matching SHA-256 digests provide strong evidence of identical file contents when compared against a trusted reference.

However, hashing alone does not establish:

- File authenticity.
- File ownership.
- Accuracy of collected information.
- Whether evidence was modified before hashing.
- A complete forensic chain of custody.

### Pending Evidence Verification

The following controlled procedure was planned but its results were not submitted during the laboratory:

```bash
sha256sum -c SHA256SUMS.txt

cp arp-baseline.txt arp-baseline-test.txt

sha256sum arp-baseline.txt arp-baseline-test.txt

echo "Integrity test" >> arp-baseline-test.txt

sha256sum arp-baseline.txt arp-baseline-test.txt
```

The expected result is that identical files initially produce matching hashes, while modification of the test copy produces a different digest.

The original evidence must remain unchanged.

## 24. Security Findings

### NET-SEC-002-F001 — Consistent Gateway Mapping

**Classification:** Informational

The gateway IPv4 address `10.0.2.2` was consistently associated with MAC address `52:54:00:12:35:00` across the submitted neighbour table, ARP reply, ICMP packet capture and baseline.

No unexpected gateway MAC address change was identified in the collected observations.

### NET-SEC-002-F002 — Expected Next-Hop Delivery

**Classification:** Informational

Remote ICMP traffic destined for `8.8.8.8` used the virtual gateway's MAC address for local Ethernet delivery.

This was consistent with the observed routing configuration.

### NET-SEC-002-F003 — Inherent ARP Trust Limitation

**Classification:** General security consideration

ARP ownership advertisements are not inherently authenticated.

This protocol characteristic presents potential security risks on shared local networks.

No exploitation of this characteristic was demonstrated during the laboratory.

### NET-SEC-002-F004 — Network Baseline Established

**Classification:** Positive security practice

A timestamped network configuration baseline was collected and hashed.

The baseline can support subsequent anomaly investigations, subject to independent validation and proper evidence preservation.

## 25. Troubleshooting and Knowledge Corrections

During the laboratory, I identified several gaps in my understanding.

| Initial Misconception | Corrected Understanding |
|---|---|
| A remote destination's MAC address is required | The selected local next-hop MAC is required |
| An initial ARP request uses the gateway's known MAC | Initial address discovery normally uses Ethernet broadcast |
| Gateway MAC caching explains why remote packets use it | Routing determines the next hop; caching only stores its resolved address |
| Deleting an ARP entry explains a changed gateway MAC | Cache deletion causes rediscovery, not necessarily a change in gateway identity |
| Collecting an IP address is sufficient to investigate ARP spoofing | Multiple evidence sources and independent validation are required |

The corrective process involved comparing predicted behaviour against actual terminal outputs and packet captures.

## 26. Assessment and Learning Progress

| Exercise | Score |
|---|---:|
| ARP prediction assessment | 2/3 — 66.7% |
| Remote destination packet interpretation | 35/40 — 87.5% |
| Security investigation reasoning | 24/40 — 60% |
| Final independent assessment | 34/50 — 68% |

The ARP prediction score reflects the questions as answered, including a response about the request's source MAC rather than the reply's source MAC.

My final independent assessment demonstrated improvement in identifying local and remote next-hop addresses, interpreting hash comparisons and selecting investigative tools.

However, further reinforcement is required in explaining ARP request and reply behaviour, distinguishing local and remote network destinations, and developing evidence-driven investigative procedures.

The assessments measured different competencies and should not be treated as directly comparable measurements of overall mastery.

## 27. Laboratory Statistics

| Metric | Result |
|---|---:|
| Network interfaces examined | 2 |
| IPv4 routing entries examined | 2 |
| Neighbour entries examined | 3 |
| ARP packets captured | 2 |
| Remote ICMP packets captured | 2 |
| Total packets across tcpdump experiments | 4 |
| Reported kernel packet drops | 0 |
| Successful connectivity tests | 2 |
| Network baseline files generated | 1 |
| SHA-256 digests generated for baseline | 1 |
| Confirmed security incidents | 0 |

## 28. Limitations

- Packet captures were conducted from the Ubuntu virtual machine's network interface.
- External network hops and NAT translations were not independently captured.
- Packet capture outputs were documented as terminal transcripts; no PCAP file was confirmed saved.
- The additional bytes observed in the ARP reply were not independently decoded.
- The observed gateway identity was not verified against administrative hypervisor configuration.
- The latency observations were based on single-packet connectivity tests.
- The baseline represents an observed configuration, not proof of a fully trusted network.
- No active ARP spoofing simulation was performed.
- Subsequent baseline integrity verification and the controlled file-modification experiment remain pending.

## 29. Skills Developed

### Networking

- IPv4 subnet interpretation.
- Routing table analysis.
- Next-hop identification.
- ARP resolution.
- Ethernet addressing.
- ICMP packet interpretation.
- Neighbour-cache management.
- Packet encapsulation.

### Linux Administration

- Interface inspection.
- Routing and neighbour table investigation.
- Kernel network information retrieval.
- Bash command grouping.
- Output redirection.

### Cybersecurity

- Network traffic analysis.
- ARP anomaly identification.
- Security baseline establishment.
- Evidence correlation.
- Incident classification.
- Defensive investigation planning.

### Digital Investigations

- Timestamped evidence collection.
- SHA-256 hashing.
- Evidence integrity principles.
- Distinction between observations and conclusions.

## 30. Personal Reflection

Before this laboratory, I struggled to understand why the MAC address of a remote destination was not required when communicating across different networks.

Capturing ARP and ICMP traffic helped me observe the difference between local Ethernet delivery and logical IP addressing.

The most useful part of the investigation was comparing the Ethernet destination address with the IPv4 destination address in the same captured frame.

I also learned that an unexpected network configuration change does not automatically indicate a security incident. A professional investigation requires a reliable baseline, relevant logs, packet-level evidence and independent validation.

Although my practical packet interpretation has improved, my independent assessment revealed that I still need to reinforce my understanding of ARP and network routing.

My objective is not simply to execute networking commands but to understand the mechanisms behind them and independently investigate unexpected behaviour.

## 31. Next Steps

- Complete the controlled SHA-256 integrity experiment.
- Reinforce ARP broadcast and unicast concepts.
- Practise independent subnet and routing decisions.
- Develop a Python-based network baseline comparison utility.
- Investigate defensive ARP spoofing detection in an isolated laboratory.
- Explore IPv6 Neighbour Discovery Protocol.
- Progress to SOC-004 — Network Security Alerts and Traffic Triage.

## 32. Technical References

- [Linux ip-neighbour manual](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html)
- [Linux tcpdump manual](https://www.man7.org/linux/man-pages/man1/tcpdump.1.html)

## 33. Conclusion

This laboratory successfully demonstrated the relationship between ARP, Ethernet addressing, IPv4 addressing and routing.

The captured packets established that remote network communication relies on the MAC address of the selected local next hop rather than the MAC address of the remote destination.

The laboratory also established a timestamped network security baseline and introduced an evidence-driven methodology for investigating potential ARP anomalies.

The core practical objectives were completed, with targeted knowledge reinforcement and a follow-up integrity experiment remaining outstanding.

---

**Laboratory:** NET-SEC-002

**Learning Track:** Cybersecurity, Digital Investigations, Networking & DevSecOps

**Day:** 14

**Status:** Core practical completed — continued reinforcement required.
