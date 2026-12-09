# REV-001 — Knowledge Retention, Authentication Log Analysis and Security Automation

## 1. Project Overview

This laboratory focuses on consolidating previously acquired knowledge in networking, Linux administration, Python programming, Bash scripting, SOC analysis and digital investigations.

Unlike previous guided laboratories, this exercise was designed to assess knowledge retention, problem-solving ability and the application of previously learned concepts.

The practical component involved developing a modular Python authentication log analyser and implementing equivalent log analysis operations using Bash commands.

The exercise also demonstrated the importance of boundary testing, accurate detection logic, exception handling and evidence-based investigative conclusions.

## 2. Laboratory Information

| Attribute | Details |
|---|---|
| Laboratory ID | REV-001 |
| Learning Day | Day 20 |
| Date | 8–9 December 2026 |
| Author | Femi Daniel Somuyiwa |
| Learning Track | Cybersecurity & DevSecOps Mastery |
| Category | Knowledge Retention and Security Automation |
| Operating System | Ubuntu Linux |
| Virtualisation Platform | Oracle VirtualBox |
| Programming Language | Python 3 |
| Shell | Bash |
| Current Assessment | 94.29% |
| Assessment After Corrections | 97.14% |
| Laboratory Status | In Progress |

## 3. Learning Objectives

- Consolidate networking and packet delivery fundamentals.
- Reinforce network troubleshooting methodology.
- Review Linux filesystem permissions and metadata.
- Strengthen understanding of digital evidence integrity.
- Review process and network socket correlation.
- Apply Python functions and data structures.
- Develop modular security automation programs.
- Analyse authentication records using Bash pipelines.
- Implement threshold-based security detection.
- Identify and correct programming weaknesses.
- Improve investigative reasoning and technical accuracy.

## 4. Assessment Structure

| Stage | Assessment Area | Status |
|---|---|---|
| 1 | Networking and Linux retention | Completed |
| 2 | Python and Bash programming | Completed |
| 3 | Integrated SOC investigation | Pending |
| 4 | Digital forensics and evidence reasoning | Pending |
| 5 | Assessment and knowledge gap review | Pending |

This documentation covers the first two completed stages. Remaining assessments will be documented subsequently.

---

# Part I — Networking and Linux Knowledge Retention

## 5. Networking and Packet Delivery

The following network configuration was used for the theoretical assessment:

```text
IP address:      10.0.2.15/24
Default gateway: 10.0.2.2
DNS server:      127.0.0.53
```

The assessment examined what happens when the following command is executed:

```bash
ping 8.8.8.8
```

### ARP Resolution

The destination IP address, 8.8.8.8, is outside the local subnet, 10.0.2.0/24.

Consequently, the operating system uses its routing table to determine the next hop.

Assuming the ARP cache is empty, the host resolves the default gateway's MAC address using ARP.

```text
Who has 10.0.2.2?
Tell 10.0.2.15.
```

### Destination IP Address

The destination IP address inside the outgoing IP packet remains:

```text
8.8.8.8
```

This identifies the intended remote destination, subject to mechanisms such as network address translation.

### Destination MAC Address

The destination MAC address inside the outgoing Ethernet frame is the default gateway's MAC address.

This allows the frame to reach the next hop on the local network.

### DNS Resolution

DNS resolution is not required to determine the destination because the ping command already contains a numerical IP address.

## 6. Packet Delivery Diagram

```text
Ubuntu Virtual Machine
IP: 10.0.2.15
        |
        | Destination IP: 8.8.8.8
        | Destination MAC: Gateway MAC
        |
        v
Default Gateway
IP: 10.0.2.2
        |
        | Routing and forwarding
        |
        v
Intermediate Network
        |
        v
Remote Destination
IP: 8.8.8.8
```

The key distinction is that IP addressing identifies network-layer endpoints, while Ethernet MAC addressing facilitates local link-layer delivery.

MAC addresses are replaced when packets are forwarded across routed Ethernet segments. Not every network link necessarily uses Ethernet.

### Assessment Result

10/10 — 100%

## 7. Network Troubleshooting Assessment

The following hypothetical results were presented for analysis.

### ICMP Connectivity Test

```bash
ping -c 3 8.8.8.8
```

Scenario output:

```text
3 packets transmitted, 3 received, 0% packet loss
```

This demonstrates successful ICMP communication with the specified destination during the test.

It does not establish that every TCP or UDP service is reachable.

### UDP DNS Test

```bash
dig @8.8.8.8 example.com
```

Scenario output:

```text
communications error to 8.8.8.8#53: timed out
```

This indicates that the DNS query did not receive a usable response within the expected time.

Possible explanations include packet filtering, packet loss, resolver behaviour, NAT problems and other network failures.

### TCP DNS Test

```bash
dig +tcp @8.8.8.8 example.com
```

Scenario output:

```text
status: NOERROR
ANSWER: 2
```

This demonstrates successful DNS resolution using TCP for the specified query.

## 8. Network Troubleshooting Findings

| Test | Result | Interpretation |
|---|---|---|
| ICMP ping | Successful | Basic IP reachability demonstrated |
| DNS over UDP | Timeout | UDP DNS transaction unsuccessful |
| DNS over TCP | Successful | TCP DNS transaction successful |

The combination of these observations suggests a transport-specific DNS problem.

However, the evidence does not conclusively identify the responsible device, network component or organisation.

Potential causes include:

- Virtual machine firewall configuration.
- VirtualBox NAT behaviour.
- Host operating system firewall.
- Local router configuration.
- ISP filtering.
- Upstream network devices.
- Resolver-specific UDP behaviour.

## 9. Proposed Troubleshooting Methodology

The following additional tests were proposed during the assessment.

### Test Another DNS Resolver

```bash
dig @1.1.1.1 example.com
```

Purpose: Determine whether the failure is specific to one resolver.

### Inspect UDP DNS Traffic

```bash
sudo tcpdump -ni any udp port 53
```

Purpose: Observe DNS queries and responses at the selected capture point.

### Inspect Firewall Configuration

```bash
sudo iptables -L -n
```

```bash
sudo nft list ruleset
```

Purpose: Identify potentially relevant local firewall rules.

### Test an Alternative Network

Repeat the DNS query using a mobile hotspot or another internet connection.

### Test the Host Operating System

Repeat equivalent DNS tests from the physical host to determine whether the issue is isolated to the virtual machine.

These commands were proposed as troubleshooting steps during the retention assessment. They were not newly executed during this laboratory.

## 10. Network Troubleshooting Lessons

Successful ping responses establish reachability for the tested ICMP traffic, not universal service availability.

A failed UDP DNS query alongside a successful TCP DNS query provides useful evidence of a transport-specific problem.

However, an investigator must avoid prematurely attributing the failure to an ISP or firewall.

Observing an outgoing packet without a response also does not conclusively identify the location of the failure. The capture point and local packet-processing behaviour must be considered.

### Assessment Result

9/10 — 90%

---

## 11. Linux Permissions and Digital Evidence

The following hypothetical file metadata was examined.

| Attribute | Before | After |
|---|---|---|
| Inode | 1313661 | 1313661 |
| Permissions | 0664 | 0600 |
| File Size | 54 bytes | 54 bytes |
| SHA-256 | Hash A | Hash A |
| mtime | 10:00 | 10:00 |
| ctime | 10:00 | 11:30 |

The scenario revisited concepts previously explored during the digital evidence handling laboratory.

## 12. File Permission Analysis

The permission mode changed from:

```text
0664 = rw-rw-r--
```

To:

```text
0600 = rw-------
```

| Permission Category | Before | After |
|---|---|---|
| Owner | Read and write | Read and write |
| Group | Read and write | No access |
| Others | Read | No access |

The observed change is consistent with an operation such as:

```bash
chmod 600 filename
```

This command was discussed as an explanation of the hypothetical metadata change, not executed as part of this assessment.

## 13. Understanding Filesystem Timestamps

### Modification Time — mtime

Records the file's content modification timestamp.

Writing to a file normally updates its mtime. However, the timestamp can also be explicitly adjusted using appropriate tools.

### Change Time — ctime

Records the most recent inode status change.

Operations that may update ctime include:

- Permission changes.
- Ownership changes.
- Link count changes.
- Content modifications.

The ctime is not the file creation time.

### Birth Time

Represents the creation timestamp when supported by the filesystem.

## 14. Digital Evidence Interpretation

The unchanged file size, SHA-256 fingerprint and mtime are consistent with unchanged content at the two observation checkpoints.

The changed permissions and ctime support the interpretation that filesystem metadata was modified.

However, several limitations remain:

- File content could have been modified and restored between observations.
- An unchanged inode number does not conclusively exclude file replacement because inode numbers can be reused.
- Matching content hashes do not establish unchanged filesystem metadata.
- Timestamps do not independently identify the person responsible for a modification.

The appropriate conclusion is that the observations are consistent with a metadata-only change, while intermediate activity remains unverified.

## 15. Attribution of File Modifications

Potential supporting evidence includes:

| Evidence Source | Investigative Purpose |
|---|---|
| Shell history | Identify previously entered commands |
| Audit logs | Identify recorded filesystem-related system calls |
| Authentication logs | Identify account and session activity |
| Sudo logs | Investigate recorded privileged commands |
| EDR telemetry | Associate actions with processes and execution context |

Shell history may be incomplete or modified. Audit and endpoint telemetry may also be unavailable if collection was not configured.

Even when an account is associated with an action, the account identity does not automatically establish the human identity responsible.

### Assessment Result

9.5/10 — 95%

---

## 16. Linux Processes and Network Sockets

The assessment revisited the successful process-socket correlation from SOC-006.

The following evidence was presented:

```text
10.0.2.15:55854 104.20.23.154:443
users:(("curl",pid=9101,fd=5))
uid:1000 ino:48881
```

Associated process file descriptors:

```text
0 -> /dev/pts/0
1 -> /dev/pts/0
2 -> curl-transfer.log
3 -> anon_inode:[eventfd]
4 -> anon_inode:[eventfd]
5 -> socket:[48881]
6 -> /dev/null
```

These values originated from the previous host-network correlation laboratory. They were reused for knowledge retention rather than newly collected.

## 17. Process and Socket Correlation

| Attribute | Value |
|---|---|
| Process Name | curl |
| PID | 9101 |
| File Descriptor | 5 |
| Socket Inode | 48881 |
| Local Endpoint | 10.0.2.15:55854 |
| Remote Endpoint | 104.20.23.154:443 |

The matching PID, file descriptor and socket inode associate the observed process with the network socket during the collection window.

```text
Process: curl
PID: 9101
        |
        v
File Descriptor: 5
        |
        v
Socket Inode: 48881
        |
        v
Associated Network Connection
```

A file descriptor is meaningful within its process context.

Different processes may use the same file descriptor number for unrelated resources.

## 18. Standard Input, Output and Error

| Descriptor | Name | Purpose |
|---|---|---|
| 0 | stdin | Standard input |
| 1 | stdout | Standard output |
| 2 | stderr | Standard error and diagnostic output |

The observed stderr redirection was consistent with:

```bash
2>curl-transfer.log
```

This allows diagnostic information to be preserved separately from normal output.

## 19. Volatile Process Evidence

The Linux `/proc` filesystem exposes dynamic process information.

When a process terminates and is reaped, its process-specific directory normally disappears.

This can result in the loss of access to:

- Open file descriptors.
- Process command-line arguments.
- Environment information.
- Memory mappings.
- Executable references.
- Live process relationships.

Network connections may also transition to other TCP states or disappear.

Potential surviving evidence includes previously collected logs, packet captures, audit records and endpoint telemetry, where available.

## 20. Background Process Identification

The following Bash syntax was reviewed:

```bash
PID=$!
```

Capturing `$!` immediately after launching a background command identifies the most recently launched asynchronous job.

This reduces the risk of selecting an unrelated process through a process-name search.

However, it does not prevent the captured PID from being reused after the original process terminates.

Additional identifiers, such as process start time, can improve investigative reliability.

### Assessment Result

9.5/10 — 95%

## 21. Stage 1 Assessment Summary

| Assessment Area | Score | Maximum |
|---|---:|---:|
| Networking and packet delivery | 10 | 10 |
| Network troubleshooting | 9 | 10 |
| Linux permissions and evidence | 9.5 | 10 |
| Process and socket correlation | 9.5 | 10 |
| **Total** | **38** | **40** |

Stage 1 assessment result: 95%.

---

# Part II — Python and Bash Security Automation

## 22. Practical Scenario

The practical assessment involved analysing a synthetic authentication log to identify repeated failed login attempts.

The objectives were to:

- Read authentication records from a file.
- Count total authentication events.
- Count failed authentication events.
- Calculate the authentication failure rate.
- Aggregate failed attempts by source IP address.
- Identify every IP address with at least three failed attempts.
- Reproduce equivalent analysis using Bash commands.

## 23. Laboratory Workspace

The following workspace was used:

```text
/home/dansom/security-labs/day20-retention-review
```

Laboratory preparation commands:

```bash
mkdir -p ~/security-labs/day20-retention-review

cd ~/security-labs/day20-retention-review

nano authentication.log

nano analyser.py
```

## 24. Authentication Dataset

Filename:

```text
authentication.log
```

Dataset:

```text
2026-12-09 08:00:01 FAILED root 192.168.1.10
2026-12-09 08:00:05 SUCCESS admin 192.168.1.50
2026-12-09 08:00:10 FAILED admin 192.168.1.20
2026-12-09 08:00:15 FAILED root 192.168.1.10
2026-12-09 08:00:20 FAILED student 192.168.1.30
2026-12-09 08:00:25 FAILED admin 192.168.1.10
2026-12-09 08:00:30 SUCCESS student 192.168.1.50
2026-12-09 08:00:35 FAILED root 192.168.1.20
2026-12-09 08:00:40 FAILED root 192.168.1.10
2026-12-09 08:00:45 FAILED student 192.168.1.30
```

This dataset is synthetic and was created exclusively for educational purposes.

It does not represent an actual security incident.

## 25. Log Record Structure

Each valid authentication record contains five whitespace-separated fields.

| Field | Description | Example |
|---:|---|---|
| 1 | Date | 2026-12-09 |
| 2 | Time | 08:00:01 |
| 3 | Authentication result | FAILED |
| 4 | Username | root |
| 5 | Source IP address | 192.168.1.10 |

Python uses zero-based indexing, while awk uses one-based field numbering.

| Attribute | Python Index | awk Field |
|---|---|---|
| Date | fields[0] | $1 |
| Time | fields[1] | $2 |
| Result | fields[2] | $3 |
| Username | fields[3] | $4 |
| Source IP | fields[4] | $5 |

## 26. Program Architecture

The Python analyser was organised into six functions.

```text
read_logs()
      |
      v
filter_failures()
      |
      v
extract_ips()
      |
      v
count_events()
      |
      v
generate_report()
      |
      +---- calculate_percentage()
```

| Function | Responsibility |
|---|---|
| read_logs() | Read authentication records |
| calculate_percentage() | Calculate the failure rate |
| filter_failures() | Select failed authentication events |
| extract_ips() | Extract source IP addresses |
| count_events() | Aggregate repeated values |
| generate_report() | Sort and display analysis results |

This design separates different program responsibilities into reusable functions.

## 27. Initial Python Implementation

The initial implementation submitted during the assessment was:

```python
def read_logs(filename):
    with open(filename, "r", encoding="utf-8") as file:
      return file.readlines()

def calculate_percentage(value, total):
  try:
    return (value/total) * 100
  except ZeroDivisionError:
    return None

def filter_failures(logs):
  failures = []
  for record in logs:
    fields = record.split()
    if len(fields) != 5:
      continue
    if fields[2] == "FAILED":
      failures.append(record)
  return failures

def extract_ips(failures):
  ips = []
  for record in failures:
    fields = record.split()
    ips.append(fields[4])
  return ips

def count_events(items):
  counts = {}
  for item in items:
    counts[item] = counts.get(item, 0) + 1
  return counts

def generate_report(logs, failures, ip_counts):
  total_events = len(logs)
  failed_events = len(failures)
  percentage = calculate_percentage(failed_events, total_events)
  sorted_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)

  print("=== AUTHENTICATION SECURITY REPORT ===")
  print(f"Total events: {total_events}")
  print(f"Failed events: {failed_events}")
  print(f"Failure rate: {percentage:.2f}%")
  print("\nFailed attempts per IP:")
  for ip, count in sorted_ips:
    print(f"  {ip}: {count}")
  print("\nIP address requiring investigation:")
  if sorted_ips:
    top_ip, top_count = sorted_ips[0]
    print(f" {top_ip}")

logs = read_logs("authentication.log")
failures = filter_failures(logs)
ip_counts = count_events(extract_ips(failures))
generate_report(logs, failures, ip_counts)
```

## 28. Program Execution

Command executed:

```bash
python3 analyser.py
```

Actual terminal output:

```text
=== AUTHENTICATION SECURITY REPORT ===
Total events: 10
Failed events: 8
Failure rate: 80.00%

Failed attempts per IP:
  192.168.1.10: 4
  192.168.1.20: 2
  192.168.1.30: 2

IP address requiring investigation:
 192.168.1.10
```

The initial program executed successfully and produced the expected numerical results for the supplied dataset.

## 29. Authentication Analysis Results

| Metric | Result |
|---|---:|
| Total authentication events | 10 |
| Failed authentication events | 8 |
| Successful authentication events | 2 |
| Authentication failure rate | 80% |
| Unique source IPs associated with failures | 3 |
| IP addresses meeting the threshold | 1 |

The number of successful authentication events was derived from the supplied dataset rather than separately printed by the program.

## 30. Failed Authentication Attempts by IP

| Source IP | Failed Attempts | Share of Failures |
|---|---:|---:|
| 192.168.1.10 | 4 | 50% |
| 192.168.1.20 | 2 | 25% |
| 192.168.1.30 | 2 | 25% |

Text-based visualisation:

```text
192.168.1.10  ████  4
192.168.1.20  ██    2
192.168.1.30  ██    2
```

The investigation threshold was defined as three or more failed authentication attempts per source IP address.

Only 192.168.1.10 met this threshold in the supplied dataset.

## 31. Python File Handling

The following function reads the authentication records:

```python
def read_logs(filename):
    with open(filename, "r", encoding="utf-8") as file:
      return file.readlines()
```

The function:

- Accepts a filename as an argument.
- Opens the file in read mode.
- Uses UTF-8 encoding.
- Returns a list containing the file's lines.
- Automatically closes the file when the context manager exits.

Using `readlines()` is suitable for this small laboratory dataset.

For large production log files, streaming records individually may be more memory-efficient.

## 32. Authentication Failure Filtering

```python
def filter_failures(logs):
  failures = []
  for record in logs:
    fields = record.split()
    if len(fields) != 5:
      continue
    if fields[2] == "FAILED":
      failures.append(record)
  return failures
```

The function separates each record into fields and checks the authentication result.

Records that do not contain exactly five fields are skipped.

This provides basic structural validation but does not verify timestamp formats, IP address validity or recognised authentication statuses beyond the FAILED condition.

## 33. Source IP Extraction

```python
def extract_ips(failures):
  ips = []
  for record in failures:
    fields = record.split()
    ips.append(fields[4])
  return ips
```

The source IP address is extracted from the fifth field of each failed authentication record.

Because Python indexing starts at zero, the fifth field is accessed using `fields[4]`.

## 34. Dictionary-Based Event Aggregation

```python
def count_events(items):
  counts = {}
  for item in items:
    counts[item] = counts.get(item, 0) + 1
  return counts
```

The dictionary stores each unique item as a key and its occurrence count as a value.

For the supplied dataset, the resulting dictionary is logically equivalent to:

```python
{
    "192.168.1.10": 4,
    "192.168.1.20": 2,
    "192.168.1.30": 2
}
```

The use of `get(item, 0)` provides a default count when an item has not previously been encountered.

## 35. Sorting Security Findings

The following expression sorts the dictionary entries by their associated counts:

```python
sorted_ips = sorted(
    ip_counts.items(),
    key=lambda item: item[1],
    reverse=True
)
```

| Component | Function |
|---|---|
| ip_counts.items() | Retrieve key-value pairs |
| sorted() | Produce a sorted list |
| lambda item: item[1] | Sort using the count |
| reverse=True | Sort in descending order |

Ranking repeated authentication failures helps prioritise records for further investigation.

## 36. Identified Programming Weaknesses

Although the initial program produced the expected output, two important weaknesses were identified during code review.

### Weakness 1 — Incorrect Detection Threshold Logic

The initial program used:

```python
if sorted_ips:
    top_ip, top_count = sorted_ips[0]
    print(f" {top_ip}")
```

This identifies only the IP address with the highest failure count.

It does not implement the requirement to identify every IP address with at least three failed attempts.

Consider the following hypothetical dataset:

| IP Address | Failed Attempts |
|---|---:|
| 192.168.1.10 | 7 |
| 192.168.1.20 | 5 |
| 192.168.1.30 | 3 |
| 192.168.1.40 | 1 |

The initial program would identify only 192.168.1.10, although three addresses meet the threshold.

It would also identify the highest-ranked IP even if no address met the threshold.

This demonstrates that correct output for one dataset does not necessarily establish correct general-purpose logic.

### Weakness 2 — Incomplete Exception Handling

The percentage function anticipated division by zero:

```python
def calculate_percentage(value, total):
  try:
    return (value/total) * 100
  except ZeroDivisionError:
    return None
```

However, the report attempted to format the returned value directly:

```python
print(f"Failure rate: {percentage:.2f}%")
```

If the file were empty, the percentage function would return `None`.

Attempting to format `None` using `.2f` would raise a TypeError.

The initial exception handling therefore did not cover the subsequent use of the returned value.

This issue was identified through code inspection rather than an observed empty-file execution.

## 37. Corrective Python Implementation

Following feedback, the following revised implementation was submitted:

```python
def read_logs(filename):
    with open(filename, "r", encoding="utf-8") as file:
      return file.readlines()

def calculate_percentage(value, total):
  try:
    return (value/total) * 100
  except ZeroDivisionError:
    return None

def filter_failures(logs):
  failures = []
  for record in logs:
    fields = record.split()
    if len(fields) != 5:
      continue
    if fields[2] == "FAILED":
      failures.append(record)
  return failures

def extract_ips(failures):
  ips = []
  for record in failures:
    fields = record.split()
    ips.append(fields[4])
  return ips

def count_events(items):
  counts = {}
  for item in items:
    counts[item] = counts.get(item, 0) + 1
  return counts

def generate_report(logs, failures, ip_counts):
  total_events = len(logs)
  failed_events = len(failures)
  percentage = calculate_percentage(failed_events, total_events)
  sorted_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)

  print("=== AUTHENTICATION SECURITY REPORT ===")
  print(f"Total events: {total_events}")
  print(f"Failed events: {failed_events}")

  # Correction 2: show N/A when percentage is None
  if percentage is None:
    print("Failure rate: N/A")
  else:
    print(f"Failure rate: {percentage:.2f}%")

  print("\nFailed attempts per IP:")
  for ip, count in sorted_ips:
    print(f"  {ip}: {count}")

  # Correction 1: every IP with three or more failed attempts
  print("\nIPs with 3 or more failed attempts:")
  for ip, count in sorted_ips:
    if count >= 3:
      print(f"  {ip}: {count}")

  print("\nIP address requiring investigation:")
  if sorted_ips:
    top_ip, top_count = sorted_ips[0]
    print(f" {top_ip}")

logs = read_logs("authentication.log")
failures = filter_failures(logs)
ip_counts = count_events(extract_ips(failures))
generate_report(logs, failures, ip_counts)
```

The revised implementation is reproduced as submitted. No additional corrections have been silently incorporated.

Runtime output for this revised version was not submitted during the assessment.

## 38. Correction 1 — Threshold-Based Detection

```python
for ip, count in sorted_ips:
    if count >= 3:
      print(f"  {ip}: {count}")
```

The corrected logic evaluates every IP address against the specified threshold.

This allows multiple qualifying IP addresses to be reported rather than only the highest-ranked address.

## 39. Correction 2 — Handling Undefined Percentages

```python
if percentage is None:
    print("Failure rate: N/A")
else:
    print(f"Failure rate: {percentage:.2f}%")
```

The corrected reporting logic checks whether the percentage calculation returned a valid numerical value.

If the result is undefined because the total number of events is zero, the report displays N/A instead of attempting numerical formatting.

## 40. Remaining Reporting Weakness

The revised program retained the original highest-IP reporting section:

```python
print("\nIP address requiring investigation:")
if sorted_ips:
    top_ip, top_count = sorted_ips[0]
    print(f" {top_ip}")
```

This section remains potentially misleading because it labels the highest-ranked IP as requiring investigation regardless of its failure count.

A proposed improvement is to rename the section:

```python
print("\nIP address with the most failed attempts:")
if sorted_ips:
    top_ip, top_count = sorted_ips[0]
    print(f" {top_ip}: {top_count}")
```

Alternatively, the redundant section can be removed.

This improvement was recommended but was not confirmed as implemented.

## 41. Initial Python Assessment

| Requirement | Score | Maximum |
|---|---:|---:|
| File handling | 3 | 3 |
| Total event counting | 3 | 3 |
| Failed event counting | 3 | 3 |
| Percentage calculation | 3 | 3 |
| Dictionary aggregation | 5 | 5 |
| Threshold-based detection | 1 | 3 |
| **Total** | **18** | **20** |

Initial Python assessment: 90%.

---

# Part III — Bash Authentication Log Analysis

## 42. Filtering Failed Authentication Events

Two approaches were submitted for extracting failed authentication events.

### Approach 1 — grep

```bash
grep "FAILED" authentication.log
```

This searches for lines containing the specified text.

### Approach 2 — awk

```bash
awk '$3 == "FAILED"' authentication.log
```

This evaluates the third field of each record and selects records where the authentication status is FAILED.

For this structured dataset, the awk approach provides more precise field-based filtering.

## 43. Expected Failed Authentication Records

The following output is derived from the supplied dataset:

```text
2026-12-09 08:00:01 FAILED root 192.168.1.10
2026-12-09 08:00:10 FAILED admin 192.168.1.20
2026-12-09 08:00:15 FAILED root 192.168.1.10
2026-12-09 08:00:20 FAILED student 192.168.1.30
2026-12-09 08:00:25 FAILED admin 192.168.1.10
2026-12-09 08:00:35 FAILED root 192.168.1.20
2026-12-09 08:00:40 FAILED root 192.168.1.10
2026-12-09 08:00:45 FAILED student 192.168.1.30
```

Actual Bash terminal output was not submitted. The commands were assessed for correctness through inspection.

## 44. Aggregating Failed Attempts by IP

The following Bash pipeline was submitted:

```bash
awk '$3 == "FAILED" {print $5}' authentication.log | sort | uniq -c | sort -nr
```

The pipeline combines four operations:

```text
Authentication Log
        |
        v
awk — Filter failures and extract IPs
        |
        v
sort — Group identical IP addresses
        |
        v
uniq -c — Count adjacent duplicates
        |
        v
sort -nr — Rank counts numerically
```

## 45. Bash Pipeline Breakdown

### Stage 1 — Filtering and Extraction

```bash
awk '$3 == "FAILED" {print $5}' authentication.log
```

Expected output:

```text
192.168.1.10
192.168.1.20
192.168.1.10
192.168.1.30
192.168.1.10
192.168.1.20
192.168.1.10
192.168.1.30
```

### Stage 2 — Sorting

```bash
sort
```

Expected intermediate output:

```text
192.168.1.10
192.168.1.10
192.168.1.10
192.168.1.10
192.168.1.20
192.168.1.20
192.168.1.30
192.168.1.30
```

Sorting groups identical IP addresses together.

### Stage 3 — Counting

```bash
uniq -c
```

Expected intermediate output:

```text
4 192.168.1.10
2 192.168.1.20
2 192.168.1.30
```

The `uniq -c` command counts adjacent identical lines.

### Stage 4 — Numerical Ranking

```bash
sort -nr
```

Illustrative final output:

```text
4 192.168.1.10
2 192.168.1.30
2 192.168.1.20
```

The ordering of entries with equal counts may depend on sorting behaviour and locale.

These intermediate and final outputs are expected results derived from the dataset, not captured terminal evidence.

## 46. Python and Bash Comparison

| Operation | Python | Bash Pipeline |
|---|---|---|
| Read records | open() | awk |
| Filter failures | Conditional statements | awk condition |
| Extract IPs | split() | print $5 |
| Aggregate events | Dictionary | sort and uniq -c |
| Rank findings | sorted() | sort -nr |
| Apply threshold | if count >= 3 | Additional awk condition |
| Handle errors | try/except | Exit statuses and conditions |

The exercise demonstrates that the same analytical problem can be solved using different programming languages and command-line tools.

The fundamental problem-solving workflow remains consistent:

```text
Input → Filtering → Extraction → Aggregation → Ranking → Reporting
```

## 47. Bash Assessment

| Requirement | Score | Maximum |
|---|---:|---:|
| Failed authentication filtering | 5 | 5 |
| Source IP aggregation | 5 | 5 |
| **Total** | **10** | **10** |

Bash assessment result: 100%, based on command inspection.

---

# Part IV — Security Findings and Software Quality

## 48. Preliminary Security Findings

The synthetic authentication dataset contained eight failed attempts and two successful attempts.

The address 192.168.1.10 accounted for four of the eight failed authentication events.

This represents 50% of all recorded failures.

The address met the laboratory investigation threshold of three or more failed attempts.

| Finding | Assessment |
|---|---|
| Authentication failure rate | 80% |
| Most frequent failed source IP | 192.168.1.10 |
| Failed attempts from that IP | 4 |
| Threshold exceeded or met | Yes |
| Confirmed malicious activity | Not established |
| Confirmed compromise | Not established |

Repeated authentication failures may warrant investigation, but the count alone does not establish a brute-force attack or successful compromise.

Additional evidence would be required to establish malicious intent, account compromise or unauthorised access.

## 49. Proposed Boundary Testing

The initial program was successfully executed against the supplied dataset.

Additional tests were identified to assess reliability beyond the initial input.

| Test ID | Scenario | Expected Behaviour | Status |
|---|---|---|---|
| T001 | Original dataset | 10 events, 8 failures, 80% | Passed — initial version |
| T002 | Revised program, original dataset | Correct totals and threshold report | Pending |
| T003 | Empty file | Failure rate displays N/A | Pending |
| T004 | Multiple IPs meeting threshold | Report every qualifying IP | Pending |
| T005 | No IP meets threshold | No IP classified by threshold | Pending |
| T006 | Exactly three failures | Include the qualifying IP | Pending |
| T007 | Malformed records | Handle or report invalid records | Pending |
| T008 | Missing input file | Controlled error handling | Pending |
| T009 | Invalid IP address | Reject or report invalid value | Pending |
| T010 | Successful events only | Zero failures and no qualifying IPs | Pending |

The threshold and empty-file corrections were assessed through code inspection. Their runtime behaviour has not yet been independently verified.

## 50. Current Program Limitations

- The input filename is hardcoded.
- The program loads all records into memory.
- Missing-file and permission errors are not explicitly handled.
- Malformed records are excluded from failure counts but remain included in the total line count.
- Source IP addresses are not validated.
- Date and time fields are not validated.
- Unknown authentication statuses are not explicitly reported.
- The threshold is fixed at three failed attempts.
- No time-window-based detection is implemented.
- The highest-ranked IP is still labelled as requiring investigation regardless of its count.
- The revised program has not been tested against boundary datasets.
- No automated unit tests have been implemented.
- No SHA-256 evidence manifest has been generated for this laboratory.

These limitations distinguish the current educational implementation from a production-ready security monitoring application.

## 51. Recommended Future Improvements

Future development may include:

- Command-line filename arguments.
- Configurable detection thresholds.
- Streaming log processing.
- IP address validation.
- Timestamp validation.
- Explicit malformed-record reporting.
- Improved exception handling.
- Time-window-based authentication failure detection.
- Correlation by both source IP and username.
- Structured JSON or CSV reporting.
- Automated unit testing.
- Evidence integrity verification.
- Integration with SIEM and endpoint monitoring systems.

These improvements are proposed future work and have not been implemented in the submitted program.

## 52. Software Engineering Lessons

One of the principal lessons from this laboratory is that successful program execution does not necessarily establish correct program behaviour across different conditions.

The initial Python analyser produced the expected results for the supplied dataset but did not correctly implement the general investigation threshold.

The initial implementation also anticipated division by zero without adequately handling the resulting `None` value in the reporting function.

These weaknesses demonstrate the importance of:

- Understanding functional requirements.
- Testing boundary conditions.
- Validating function return values.
- Distinguishing ranking from classification.
- Reviewing assumptions about input data.
- Testing beyond the initial successful execution.

These principles are particularly important when developing cybersecurity automation tools because incorrect detection logic can produce false positives or overlook relevant security events.

---

# Part V — Assessment and Professional Development

## 53. Current Laboratory Assessment

| Assessment Area | Score | Maximum | Percentage |
|---|---:|---:|---:|
| Networking and Linux retention | 38 | 40 | 95% |
| Initial Python programming | 18 | 20 | 90% |
| Bash programming | 10 | 10 | 100% |
| **Current Total** | **66** | **70** | **94.29%** |

## 54. Assessment After Corrections

| Assessment Area | Score | Maximum |
|---|---:|---:|
| Networking and Linux retention | 38 | 40 |
| Revised Python assessment | 20 | 20 |
| Bash programming | 10 | 10 |
| **Total** | **68** | **70** |

Corrective assessment result: 97.14%.

The original assessment score is retained separately to distinguish initial performance from improvement following feedback.

The revised score reflects the instructor's code-review assessment of the requested corrections. It does not establish that the program passed all proposed tests or that the remaining reporting weakness was removed.

## 55. Overall Laboratory Progress

| Stage | Maximum Marks | Current Score | Status |
|---|---:|---:|---|
| Networking and Linux | 40 | 38 | Completed |
| Python and Bash | 30 | 28 | Completed |
| Integrated SOC investigation | 30 | — | Pending |
| Digital forensics reasoning | 20 | — | Pending |
| **Total** | **120** | **66 assessed so far** | In Progress |

Two of the five planned learning stages have been completed.

The current percentage is calculated using the 70 marks assessed so far, not the full 120-mark laboratory.

The final Day 20 assessment remains pending.

## 56. Competencies Reviewed and Demonstrated

| Competency | Evidence |
|---|---|
| Networking fundamentals | ARP, routing and packet delivery assessment |
| Network troubleshooting | ICMP, UDP and TCP DNS reasoning |
| Linux administration | Permission and timestamp interpretation |
| Digital investigations | Evidence limitations and attribution reasoning |
| Process investigation | PID, file descriptor and socket inode correlation |
| Python programming | Modular authentication log analyser |
| Data structures | List and dictionary manipulation |
| Exception handling | Division-by-zero and None handling |
| Bash programming | grep, awk, sort and uniq pipelines |
| Security automation | Threshold-based authentication analysis |
| Software engineering | Code review and corrective development |

## 57. Relevance to Cybersecurity and DevSecOps

| Professional Area | Application |
|---|---|
| SOC Analysis | Authentication event analysis and alert prioritisation |
| Digital Investigations | Evidence interpretation and account attribution |
| Threat Hunting | Identification of repeated authentication failures |
| Linux Administration | Filesystem and process investigation |
| Security Automation | Automated filtering, aggregation and reporting |
| DevSecOps | Reliable scripting, input validation and testing |
| Incident Response | Evidence-based classification and investigation |

The laboratory reinforces the relationship between operating system knowledge, networking fundamentals and programming competence.

## 58. Personal Reflection

This laboratory helped me consolidate concepts that I had previously studied across networking, Linux administration, digital investigations and security automation.

Rather than focusing on new tools, I revisited earlier concepts and applied them to theoretical and practical problems.

The Python exercise was particularly useful because it demonstrated the importance of understanding the requirements of a program beyond producing the expected output.

My initial authentication analyser correctly counted failed login attempts and ranked the associated IP addresses. However, the initial implementation identified only the highest-ranked IP rather than every IP address meeting the investigation threshold.

I also identified a weakness in the way the reporting function handled the return value from the percentage calculation.

Correcting these issues reinforced my understanding of conditional statements, function return values and defensive programming.

The Bash exercise further demonstrated that the same analytical problem could be solved using different tools while maintaining the same underlying logic.

Going forward, I intend to place greater emphasis on boundary testing, input validation, independent debugging and the reliability of security automation programs.

## 59. Repository Structure

```text
lab-001-knowledge-retention/
├── README.md
├── scripts/
│   └── analyser.py
└── datasets/
    └── authentication.log
```

The Python script should contain the submitted implementation being documented.

The dataset contains synthetic authentication records only.

## 60. Reproducing the Practical Exercise

Requirements:

- Linux environment.
- Python 3.
- Bash.
- awk.
- grep.
- GNU coreutils.

The current Python script expects `authentication.log` in its working directory.

From the repository's laboratory directory, execute:

```bash
cd datasets

python3 ../scripts/analyser.py
```

To reproduce the Bash filtering operation:

```bash
awk '$3 == "FAILED"' authentication.log
```

To reproduce the aggregation operation:

```bash
awk '$3 == "FAILED" {print $5}' authentication.log | sort | uniq -c | sort -nr
```

These reproduction commands are provided for the proposed repository structure and have not been executed against the uploaded repository.

## 61. References and Further Reading

- [Python Documentation — Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python Documentation — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Documentation — Input and Output](https://docs.python.org/3/tutorial/inputoutput.html)
- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/)
- [GNU awk User's Guide](https://www.gnu.org/software/gawk/manual/)
- [GNU Coreutils Documentation](https://www.gnu.org/software/coreutils/manual/)

## 62. Conclusion

The completed stages of REV-001 successfully reviewed networking fundamentals, Linux process and filesystem concepts, digital evidence reasoning and security automation.

A modular Python authentication log analyser was developed and successfully executed against a synthetic dataset.

Two programming weaknesses were identified and addressed through corrective code development.

Equivalent authentication log analysis operations were also demonstrated through submitted Bash commands.

The current assessment result is 94.29%, with a corrective assessment result of 97.14%.

Further runtime testing, integrated SOC investigation and digital forensics assessment remain outstanding.

---

**Author:** Femi Daniel Somuyiwa

**Learning Track:** Cybersecurity & DevSecOps Mastery

**Focus Areas:** Networking | Linux | Python | Bash | SOC Analysis | Digital Investigations | Security Automation

**Laboratory Status:** In Progress

**Completed Stages:** 2/5

**Current Assessment:** 94.29%
