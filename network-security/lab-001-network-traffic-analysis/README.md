# NET-SEC-001 — Network Traffic Analysis and Packet Inspection

## 1. Lab Overview

| Attribute | Description |
|---|---|
| Lab ID | NET-SEC-001 |
| Learning Day | Day 12 |
| Date | 28–29 November 2026 |
| Category | Network Security and Digital Forensics |
| Environment | Ubuntu 26.04.1 LTS on Oracle VirtualBox |
| Network Configuration | NAT |
| Difficulty | Intermediate |
| Investigation Type | Controlled Network Traffic Analysis |
| Practical Status | Completed |
| Evidence Integrity | Verified |

## 2. Objective

The objective of this laboratory exercise was to develop practical proficiency in network traffic analysis, protocol inspection, encrypted communication analysis and digital evidence preservation.

The investigation focused on understanding how network communication occurs across different networking layers and how cybersecurity professionals can collect, interpret and preserve network evidence.

### Learning Objectives

- Understand data encapsulation and decapsulation.
- Investigate network interfaces, IP addressing and routing.
- Capture and analyse ICMP, TCP and UDP traffic.
- Understand TCP connection establishment, data exchange and termination.
- Investigate DNS communication.
- Identify network checksum and segmentation offloading behaviour.
- Compare plaintext HTTP and encrypted HTTPS communication.
- Examine TLS negotiation and digital certificates.
- Capture and preserve network evidence in PCAP format.
- Verify evidence integrity using SHA-256.
- Reconstruct application-layer conversations using Wireshark.

## 3. Laboratory Environment

| Component | Configuration |
|---|---|
| Host Operating System | Windows |
| Guest Operating System | Ubuntu 26.04.1 LTS |
| Virtualisation | Oracle VirtualBox |
| Network Interface | enp0s3 |
| IPv4 Address | 10.0.2.15/24 |
| Default Gateway | 10.0.2.2 |
| MAC Address | 08:00:27:7c:2c:ba |
| MTU | 1500 bytes |
| DNS Resolver Used | 8.8.8.8 |
| Investigation Target | example.com |

### Tools Used

- ip
- resolvectl
- ping
- tcpdump
- dig
- curl
- ethtool
- file
- stat
- sha256sum
- Wireshark
- capinfos

All experiments involved controlled traffic generated from my own laboratory environment.

## 4. Network Interface and Configuration Investigation

### Commands Executed

```bash
mkdir -p ~/security-labs/day12-network-analysis
cd ~/security-labs/day12-network-analysis

ip -br addr
ip link show
ip route
resolvectl status

command -v tcpdump
command -v wireshark
```

### Observed IPv4 Configuration

```text
lo       UNKNOWN    127.0.0.1/8
enp0s3   UP         10.0.2.15/24
```

IPv6 addresses were also present on the network interfaces.

### Routing Table

```text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100

10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
```

### Findings

The virtual machine was operating with an active Ethernet interface and a default route consistent with VirtualBox NAT networking.

The /24 prefix corresponds to the subnet mask 255.255.255.0.

| Subnet Attribute | Value |
|---|---|
| Network Address | 10.0.2.0 |
| Broadcast Address | 10.0.2.255 |
| First Usable Address | 10.0.2.1 |
| Last Usable Address | 10.0.2.254 |
| Conventional Usable Host Addresses | 254 |

The system used a DNS stub resolver configuration. The current DNS server was 8.8.8.8, with additional configured DNS servers.

### Security Relevance

Network interface and routing information establishes a baseline for investigating connectivity failures, unexpected gateways, unauthorised DNS changes and suspicious network configurations.

## 5. ICMP Packet Analysis

### Commands Executed

Terminal 1:

```bash
sudo tcpdump -i enp0s3 -nn -c 6 icmp
```

Terminal 2:

```bash
ping -c 3 10.0.2.2
```

### Representative Captured Output

```text
21:51:34.020818 IP 10.0.2.15 > 10.0.2.2:
ICMP echo request, id 35525, seq 1, length 64

21:51:34.021607 IP 10.0.2.2 > 10.0.2.15:
ICMP echo reply, id 35525, seq 1, length 64
```

### Results

| Metric | Result |
|---|---|
| Echo Requests | 3 |
| Echo Replies | 3 |
| Packets Captured | 6 |
| Packet Loss | 0% |
| Kernel Capture Drops | 0 |
| Minimum RTT | 0.587 ms |
| Average RTT | 1.284 ms |
| Maximum RTT | 2.210 ms |

### Troubleshooting

The initial tcpdump session captured zero packets because it was stopped before the ping traffic was generated.

The experiment was repeated using two terminals so that packet collection and traffic generation occurred concurrently.

The repeated experiment successfully captured all six expected ICMP packets.

### Technical Interpretation

ICMP operates directly over IP and does not use TCP or UDP port numbers.

The ping command generated 56 bytes of application payload, with an additional eight-byte ICMP header.

Including the standard 20-byte IPv4 header produced an 84-byte IP packet.

### Security Relevance

ICMP traffic can support network troubleshooting and host discovery. Abnormal ICMP behaviour may also indicate reconnaissance, flooding or covert communication.

The observed activity was authorised and benign.

## 6. TCP Connection Lifecycle Investigation

### Commands Executed

Terminal 1:

```bash
sudo tcpdump -i enp0s3 -nn -c 15 'tcp port 80'
```

Terminal 2:

```bash
curl -4 --http1.1 --noproxy '*' -I --max-time 15 http://example.com
```

### Connection Details

| Attribute | Value |
|---|---|
| Source IP | 10.0.2.15 |
| Source Port | 35648 |
| Destination IP | 104.20.23.154 |
| Destination Port | 80 |
| Protocol | TCP |
| Packets Captured | 11 |

### TCP Three-Way Handshake

Representative output:

```text
10.0.2.15.35648 > 104.20.23.154.80:
Flags [S], seq 2468680210

104.20.23.154.80 > 10.0.2.15.35648:
Flags [S.], seq 2456392705, ack 2468680211

10.0.2.15.35648 > 104.20.23.154.80:
Flags [.], ack 1
```

The three-way handshake established the TCP connection.

The client initiated communication using SYN, the server responded with SYN-ACK, and the client completed the handshake with ACK.

### Application Data Exchange

```text
Flags [P.], seq 1:77, ack 1, length 76:
HTTP: HEAD / HTTP/1.1

Flags [P.], seq 1:317, ack 77, length 316:
HTTP: HTTP/1.1 200 OK
```

The client transmitted 76 bytes of HTTP request data. The server returned 316 bytes of HTTP response data.

The acknowledgement numbers demonstrated how TCP tracks successfully received bytes.

### TCP Connection Termination

The connection terminated through a FIN and ACK exchange.

No retransmissions or TCP resets were apparent in the observed output.

### Packet Distribution

| Connection Phase | Packets |
|---|---:|
| Connection Establishment | 3 |
| Application Data Exchange and Acknowledgements | 4 |
| Connection Termination | 4 |
| Total | 11 |

The observed connection duration was approximately 532.414 milliseconds.

### Security Relevance

Understanding TCP flags, sequence numbers, acknowledgement numbers and connection states is essential for investigating port scans, SYN floods, connection anomalies and suspicious network activity.

## 7. DNS and UDP Investigation

### Commands Executed

Terminal 1:

```bash
sudo tcpdump -i enp0s3 -nn -vv -c 2 'udp port 53'
```

Terminal 2:

```bash
dig @8.8.8.8 example.com A
```

### Captured DNS Query

```text
10.0.2.15.49787 > 8.8.8.8.53:
[bad udp cksum 0x1c6c -> 0x7150!]
23020+ [1au] A? example.com.
```

### Captured DNS Response

```text
8.8.8.8.53 > 10.0.2.15.49787:
[udp sum ok]
23020$ q: A? example.com.
2/0/1
example.com. A 104.20.23.154,
example.com. A 172.66.147.243
```

### DNS Findings

| Attribute | Result |
|---|---|
| DNS Resolver | 8.8.8.8 |
| Transport Protocol | UDP |
| Source Port | 49787 |
| Destination Port | 53 |
| Transaction ID | 23020 |
| Query Type | A |
| Response Status | NOERROR |
| Answer Records | 2 |
| DNS TTL | 300 seconds |
| Query Time Reported by dig | 142 ms |
| Packets Captured | 2 |

### Resolved Addresses

```text
example.com.  300  IN  A  104.20.23.154
example.com.  300  IN  A  172.66.147.243
```

### Technical Interpretation

Unlike TCP, UDP does not require a connection-establishment handshake before transmitting application data.

The DNS transaction ID, source port and queried domain provided evidence for correlating the request with its corresponding response.

The two returned IP addresses were consistent with earlier domain intelligence investigations.

The DNS record TTL of 300 seconds was distinguished from the IPv4 packet TTL of 64.

### Security Relevance

DNS analysis can assist investigations involving suspicious domains, malware communications, unexpected DNS resolvers, DNS tunnelling and unusual query patterns.

Multiple IP addresses associated with one domain should not automatically be interpreted as suspicious.

## 8. Network Checksum Offloading Investigation

### Initial Observation

The outgoing DNS query contained the following warning:

```text
[bad udp cksum 0x1c6c -> 0x7150!]
```

Despite the warning, the DNS transaction completed successfully.

### Investigation Commands

```bash
command -v ethtool
sudo ethtool -k enp0s3
```

### Relevant Configuration

```text
rx-checksumming: off
tx-checksumming: on
tx-checksum-ip-generic: on
scatter-gather: on
tcp-segmentation-offload: on
generic-segmentation-offload: on
generic-receive-offload: on
large-receive-offload: off
```

### Analysis

The enabled transmit checksum offloading configuration indicated that outgoing packets could be captured before their final transport checksum was calculated.

The successful DNS response, matching transaction ID and valid incoming checksum supported this interpretation.

### Assessment

The warning was assessed with high confidence as a benign capture artefact associated with checksum offloading.

A controlled before-and-after experiment was not performed, so the precise cause was not conclusively established.

No offloading settings were changed.

### Lesson Learned

Packet analyser warnings should be investigated in the context of operating system and network adapter configurations before being classified as evidence of malicious activity.

## 9. Plaintext HTTP Investigation

### Commands Executed

Terminal 1:

```bash
sudo tcpdump -i enp0s3 -nn -s 0 -A 'tcp port 80'
```

Terminal 2:

```bash
curl -4 --http1.1 --noproxy '*' -I --max-time 15 http://example.com
```

### Captured HTTP Request

```http
HEAD / HTTP/1.1
Host: example.com
User-Agent: curl/8.18.0
Accept: */*
```

### Selected Response Headers

```http
HTTP/1.1 200 OK
Date: Sun, 29 Nov 2026 00:55:32 GMT
Content-Type: text/html; charset=utf-8
Connection: keep-alive
Server: cloudflare
Last-Modified: Thu, 26 Nov 2026 17:29:13 GMT
Allow: GET, HEAD
Accept-Ranges: bytes
Age: 5959
cf-cache-status: HIT
CF-RAY: a61da5be7aa1b915-AMS
alt-svc: h3=":443"; ma=86400
```

### Results

| Attribute | Result |
|---|---|
| Source IP | 10.0.2.15 |
| Source Port | 38912 |
| Destination IP | 172.66.147.243 |
| Destination Port | 80 |
| Request Payload | 76 bytes |
| Response Payload | 319 bytes |
| Packets Captured | 11 |
| Connection Duration | 550.656 ms |

### Findings

The HTTP request and response headers were directly readable from the captured network traffic.

The destination IP differed from the previous TCP experiment but matched the second A record obtained during DNS resolution.

The exact reason for the client's address selection was not established.

### Security Relevance

Plaintext HTTP does not inherently provide confidentiality, cryptographic integrity or server authentication.

Sensitive information transmitted through unencrypted HTTP may be exposed to network observers.

No credentials or other sensitive application information were intentionally transmitted during this experiment.

## 10. HTTPS and TLS Investigation

### Commands Executed

Terminal 1:

```bash
sudo tcpdump -i enp0s3 -nn -s 0 -A 'tcp port 443'
```

Terminal 2:

```bash
curl -4 --http1.1 --noproxy '*' -v -I --max-time 15 https://example.com
```

### Connection Details

| Attribute | Result |
|---|---|
| Source IP | 10.0.2.15 |
| Source Port | 35714 |
| Destination IP | 104.20.23.154 |
| Destination Port | 443 |
| TLS Version | TLS 1.3 |
| Application Protocol | HTTP/1.1 |
| Packets Captured | 25 |
| Connection Duration | 729.088 ms |
| HTTP Status | 200 OK |

### TLS Negotiation

```text
SSL connection using TLSv1.3 /
TLS_AES_256_GCM_SHA384 /
X25519MLKEM768 /
id-ecPublicKey
```

### Observed TLS Messages

- ClientHello
- ServerHello
- ChangeCipherSpec compatibility messages
- Encrypted Extensions
- Certificate
- CertificateVerify
- Finished
- NewSessionTicket

### Cryptographic Components

| Component | Function |
|---|---|
| TLS 1.3 | Secure communication protocol |
| AES-256-GCM | Authenticated encryption |
| SHA-384 | Handshake hashing and key derivation |
| X25519MLKEM768 | Hybrid classical and post-quantum key establishment |
| Elliptic-Curve Public Key | Certificate authentication |

The negotiated hybrid key establishment combined X25519 with ML-KEM-768.

Although post-quantum key establishment was used, certificate authentication relied on conventional elliptic-curve cryptography. Therefore, the connection was not classified as fully post-quantum secure.

## 11. Digital Certificate Investigation

### Observed Certificate Details

| Attribute | Value |
|---|---|
| Common Name | example.com |
| Issuer | Cloudflare TLS Issuing ECC CA 3 |
| Issuing Organisation | SSL Corporation |
| Valid From | 24 November 2026, 23:48:34 GMT |
| Valid Until | 22 February 2027, 23:53:08 GMT |
| Leaf Public Key | EC/prime256v1 |
| Key Size | 256 bits |
| Signature Algorithm | ECDSA with SHA-256 |
| Hostname Verification | Successful |
| Certificate Verification | Successful |

### Trust Configuration

```text
CAfile: /etc/ssl/certs/ca-certificates.crt
CApath: /etc/ssl/certs
```

### Verification Output

```text
subjectAltName: "example.com" matches cert's "example.com"

SSL certificate verified via OpenSSL.
```

### Findings

The certificate identity matched the requested hostname, and certificate verification succeeded under the client's trust configuration.

The exact names of all higher-level certificate authorities were not available in the collected output.

A valid certificate does not independently establish that a website's content is safe or trustworthy.

## 12. TLS Visibility and Segmentation Offloading

### TLS Metadata Visibility

Although HTTPS application data was encrypted, the captured ClientHello contained readable references to:

```text
example.com
http/1.1
```

These were consistent with Server Name Indication and the offered Application-Layer Protocol Negotiation value.

IP addresses, ports, packet sizes and connection timing also remained observable.

### Segmentation Offloading Observation

The outgoing ClientHello appeared as a TCP payload of 1568 bytes.

```text
seq 1:1569, ack 1, length 1568
```

The server subsequently acknowledged:

```text
ack 1461
ack 1569
```

The acknowledgement pattern was consistent with segmentation into payloads of 1460 bytes and 108 bytes.

The earlier ethtool output confirmed that TCP segmentation offloading and generic segmentation offloading were enabled.

### Assessment

The observation was strongly consistent with segmentation offloading in the virtual networking environment.

Physical packet boundaries were not independently verified outside the virtual machine.

## 13. HTTP and HTTPS Comparison

| Attribute | HTTP | HTTPS |
|---|---|---|
| Destination Port | 80 | 443 |
| TCP Connection | Yes | Yes |
| TLS Negotiation | No | Yes |
| HTTP Headers Visible in Capture | Yes | No |
| Certificate Authentication | No | Yes |
| Application Data Encryption | No | Yes |
| Packets Captured | 11 | 25 |
| Observed Duration | 550.656 ms | 729.088 ms |

The experiments demonstrated the confidentiality provided by TLS.

The packet count and timing differences were obtained from individual connections using different destination IP addresses. They should not be interpreted as a general performance benchmark.

## 14. Wireshark Installation and Verification

Wireshark was initially unavailable in the executable path.

Following installation, the version was verified using:

```bash
wireshark --version
```

### Observed Output

```text
Wireshark 4.6.4.

Bit width: 64-bit
Compiler: GCC 15.2.0
GLib: 2.87.3
```

Wireshark was subsequently used for offline packet analysis without requiring privileged graphical execution.

## 15. PCAP Evidence Acquisition

A separate controlled HTTP capture was preserved for forensic analysis.

### Capture Command

```bash
sudo tcpdump -i enp0s3 -nn -s 0 \
-w evidence/http-capture.pcap \
'tcp port 80 and (host 104.20.23.154 or host 172.66.147.243)'
```

### Traffic Generation

```bash
curl -4 --http1.1 --noproxy '*' -I --max-time 15 http://example.com
```

### Evidence Verification Commands

```bash
ls -lh evidence/http-capture.pcap
file evidence/http-capture.pcap

test -r evidence/http-capture.pcap \
&& echo "Evidence file is readable" \
|| echo "Permission denied"
```

### Observed File Information

```text
-rw-r--r-- 1 tcpdump tcpdump 1.3K Nov 29 02:09
```

```text
pcap capture file, microsecond ts (little-endian)
- version 2.4 (Ethernet, capture length 262144)
```

```text
Evidence file is readable
```

The file was owned by the tcpdump service account and was readable by the normal laboratory user.

Permissions were 0644. More restrictive permissions would be appropriate for sensitive operational evidence.

## 16. Evidence Metadata and Integrity Verification

### Evidence Identification

| Attribute | Value |
|---|---|
| Evidence ID | NET-SEC-001-E001 |
| File Name | http-capture.pcap |
| File Size | 1233 bytes |
| File Format | PCAP 2.4 |
| Owner | tcpdump |
| Group | tcpdump |
| Inode | 1313583 |
| Permissions | 0644 |
| Creation Time | 2026-11-29 02:09:23.519691925 WAT |
| Modification Time | 2026-11-29 02:09:52.188688523 WAT |
| Metadata Examination | 2026-11-29 02:14:02 WAT |

### Commands Executed

```bash
date -Is
stat evidence/http-capture.pcap

sha256sum evidence/http-capture.pcap

sha256sum evidence/http-capture.pcap \
> evidence/SHA256SUMS.txt

cat evidence/SHA256SUMS.txt

sha256sum -c evidence/SHA256SUMS.txt
```

### SHA-256 Digest

```text
09ab099343f9d5db1a2631e170b4e0a68793806bcc43c42dc9b4c0fd3ed2257c
```

### Integrity Verification Result

```text
evidence/http-capture.pcap: OK
```

### Packet Count Verification

```bash
tcpdump -nn -r evidence/http-capture.pcap \
2>/dev/null | wc -l
```

Output:

```text
11
```

The recorded SHA-256 digest established an integrity baseline for subsequent examination.

A matching hash establishes consistency with that baseline, not independent proof of evidence authenticity or a complete chain of custody.

## 17. Wireshark TCP Stream Reconstruction

The preserved PCAP file was opened in Wireshark for offline analysis.

The Follow TCP Stream feature was used to reconstruct the HTTP conversation.

### Stream Identifier

```text
tcp.stream eq 0
```

### Reconstructed Request

```http
HEAD / HTTP/1.1
Host: example.com
User-Agent: curl/8.18.0
Accept: */*
```

### Observed Response Information

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Connection: keep-alive
Server: cloudflare
Allow: GET, HEAD
Age: 7214
cf-cache-status: HIT
```

### Findings

Wireshark reconstructed readable application-layer communication from the preserved packet evidence.

This demonstrated the practical application of TCP sequence tracking and stream reassembly.

The analysis was conducted offline without generating another HTTP request.

## 18. Graphical Packet Encapsulation Inspection

Frame 4 was selected for detailed protocol inspection.

### Observed Fields

| Field | Value |
|---|---|
| Frame Number | 4 |
| Frame Length | 130 bytes |
| Captured Length | 130 bytes |
| Ethernet Source | 08:00:27:7c:2c:ba |
| IPv4 Source | 10.0.2.15 |
| IPv4 Destination | 172.66.147.243 |
| TCP Source Port | 59408 |
| TCP Destination Port | 80 |
| Relative Sequence Number | 1 |
| Relative Acknowledgement Number | 1 |
| Application Protocol | HTTP |

### Inferred Encapsulation Structure

```text
Ethernet Header   14 bytes
IPv4 Header       20 bytes
TCP Header        20 bytes
HTTP Payload      76 bytes
--------------------------
Total            130 bytes
```

This reconstruction matched the observed frame length.

The individual IP and TCP header lengths were inferred from standard header sizes and the reconstructed HTTP request. They were not independently confirmed by expanding the protocol fields.

The complete destination MAC address was not visible in the screenshot.

## 19. Final Evidence Examination

### Commands Executed

```bash
sha256sum -c evidence/SHA256SUMS.txt
capinfos evidence/http-capture.pcap
```

### Final Integrity Result

```text
evidence/http-capture.pcap: OK
```

### Selected capinfos Output

```text
File name:           evidence/http-capture.pcap
File type:           Wireshark/tcpdump/... - pcap
File encapsulation:  Ethernet
Number of packets:   11
File size:           1,233 bytes
Data size:           1,033 bytes
Capture duration:    0.524632 seconds
Earliest packet time: 2026-11-29 02:09:43.304669
Latest packet time:   2026-11-29 02:09:43.829301
Data byte rate:      1,968 bytes/s
Data bit rate:       15 kbps
Average packet size: 93.91 bytes
Average packet rate: 20 packets/s
Strict time order:   True
Number of interfaces in file: 1
```

### Cryptographic Hashes

SHA-256:

```text
09ab099343f9d5db1a2631e170b4e0a68793806bcc43c42dc9b4c0fd3ed2257c
```

SHA-1:

```text
bf12a14c2f2624c476bf409b823f4486b6e1be8f
```

The SHA-256 digest calculated by capinfos matched the previously recorded sha256sum digest.

### PCAP File Structure Verification

```text
Global file header:          24 bytes
11 packet record headers:   176 bytes
Captured frame data:       1033 bytes
-------------------------------------
Total file size:           1233 bytes
```

The calculated file structure matched the observed evidence size exactly.

## 20. Summary of Experiments

| Experiment | Packets Analysed |
|---|---:|
| ICMP Connectivity Analysis | 6 |
| TCP Connection Lifecycle | 11 |
| DNS and UDP Analysis | 2 |
| Plaintext HTTP Analysis | 11 |
| HTTPS and TLS Analysis | 25 |
| Preserved HTTP PCAP | 11 |
| Total | 66 |

The experiments were separate controlled captures.

Only the final HTTP capture was preserved as a verified PCAP evidence file.

## 21. Investigation Findings

| Finding | Assessment |
|---|---|
| Network Connectivity | Operational |
| TCP Communication | Successful |
| DNS Resolution | Successful |
| Outgoing UDP Checksum Warning | Likely benign offloading artefact |
| TCP Payload Exceeding MSS | Consistent with segmentation offloading |
| HTTP Application Data | Readable plaintext |
| HTTPS Application Data | TLS-protected |
| TLS Certificate | Successfully verified |
| Hybrid Key Establishment | Observed |
| PCAP Evidence Integrity | Verified |
| Overall Activity | Authorised and benign |

## 22. Troubleshooting and Lessons Learned

The initial ICMP capture failed because packet collection and traffic generation were not performed concurrently.

The checksum warning demonstrated that apparent packet anomalies can originate from normal operating system or network adapter behaviour.

The HTTPS experiment demonstrated that encryption protects application data but does not necessarily conceal all network metadata.

The Wireshark investigation demonstrated how individual packets can be reconstructed into meaningful application-layer communication.

Evidence hashing established a reproducible method for checking whether the preserved PCAP changed during analysis.

## 23. Investigation Limitations

- Packet collection was performed inside a virtual machine rather than on the physical network.
- Physical network packet boundaries were not independently examined.
- Checksum and segmentation offloading interpretations were not conclusively verified through controlled configuration changes.
- Some Wireshark header fields remained collapsed.
- The complete destination MAC address was not recorded.
- Only one experiment was preserved as a verified PCAP file.
- Packet timestamps were not independently validated against an external time reference.
- The integrity hash does not independently prove evidence authenticity before hashing.
- This laboratory exercise was not a comprehensive network security assessment.

## 24. Future Improvements

- Capture and preserve separate DNS and HTTPS PCAP files.
- Practise advanced Wireshark display filters.
- Investigate ARP and Ethernet communication.
- Analyse TCP retransmissions and abnormal connection behaviour.
- Develop Python-based PCAP metadata analysis.
- Introduce TShark for automated packet inspection.
- Integrate network telemetry into SOC investigation workflows.
- Explore AI-assisted network analysis with independent validation of generated findings.
- Strengthen evidence storage and chain-of-custody documentation.

## 25. Personal Reflection

This laboratory exercise improved my understanding of how network communication operates beyond theoretical networking models.

By capturing actual packets, I was able to observe TCP connection establishment, DNS resolution, application data exchange and encrypted communication.

One particularly important lesson was that packet analyser warnings should not automatically be interpreted as security incidents. Understanding checksum and segmentation offloading helped me distinguish likely capture artefacts from genuine network anomalies.

I also gained practical experience in preserving digital evidence, verifying file integrity and reconstructing network conversations using Wireshark.

The exercise reinforced the importance of combining networking knowledge, Linux administration, cybersecurity analysis and digital investigation techniques.

My objective is to continue developing the technical depth required to investigate, secure and understand real-world systems rather than simply learning how to operate individual cybersecurity tools.

## 26. Conclusion

The NET-SEC-001 laboratory exercise was successfully completed.

The investigation demonstrated network traffic collection, protocol analysis, HTTP and HTTPS comparison, TLS certificate verification, packet stream reconstruction and digital evidence integrity verification.

The preserved PCAP file remained unchanged against its recorded SHA-256 baseline following offline analysis.

This laboratory exercise establishes a practical foundation for future SOC investigations, network forensics, security monitoring and automated network traffic analysis.
