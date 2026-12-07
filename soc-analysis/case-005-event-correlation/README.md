# SOC-005 — Multi-source Security Event Correlation and Automated Investigation Timeline Reconstruction

## 1. Laboratory Overview

| Attribute | Details |
|---|---|
| Lab ID | SOC-005 |
| Learning Day | Day 18 |
| Investigation Date | 6 December 2026 |
| Analyst | Femi Daniel Somuyiwa |
| Category | SOC Analysis, Digital Investigations and Security Automation |
| Operating System | Ubuntu Linux |
| Environment | Oracle VirtualBox |
| Investigation Type | Simulated suspicious SSH authentication and post-authentication activity |
| Evidence Sources | Authentication, privileged activity and network logs |
| Investigation Status | Completed |
| Incident Classification | Suspicious activity requiring further investigation |
| Preliminary Severity | High |
| Confirmed Compromise | Not established |

---

## 2. Executive Summary

This laboratory involved investigating suspicious authentication activity by correlating security events across three independent simulated log sources.

The investigation focused on identifying potentially unauthorised account access, examining privileged commands, analysing associated network activity and reconstructing a unified chronological timeline.

A total of 12 security records were analysed across authentication, privileged activity and network logs. The records contained timestamps expressed in UTC, UTC+1 and UTC−5.

Using Bash automation and Linux command-line utilities, I normalised all timestamps to UTC and generated a consolidated investigation timeline.

The investigation identified session S101, associated with the account `admin` and source IP address `192.168.1.50`, as the session requiring the highest investigative attention.

The suspicious indicators included:

- Three authentication failures preceding successful authentication from the same source IP.
- Authentication attempts targeting two different accounts.
- A privileged command targeting the Linux password hash file.
- A privileged command attempting to modify SSH configuration file permissions.
- An outbound network event associated with an external destination.

Although the combined activities were suspicious, the available evidence did not conclusively establish successful credential theft, unauthorised configuration modification, data exfiltration or system compromise.

SHA-256 verification confirmed that all three original log files matched their established integrity baseline after the investigation.

---

## 3. Investigation Objectives

The objectives of this laboratory were to:

- Analyse authentication events using Linux command-line utilities.
- Identify authentication failure patterns.
- Aggregate authentication events by source IP and username.
- Correlate security events using session identifiers.
- Understand the relationship between authentication, privileged activity and network logs.
- Normalise timestamps from different timezones.
- Automate chronological timeline reconstruction using Bash.
- Establish and verify evidence integrity using SHA-256.
- Distinguish suspicious activity from confirmed security compromise.
- Develop evidence-based incident classification and reporting skills.

---

## 4. Laboratory Environment

The investigation was conducted within an Ubuntu virtual machine.

| Component | Description |
|---|---|
| Operating System | Ubuntu Linux |
| Virtualisation Platform | Oracle VirtualBox |
| Shell | Bash |
| Local Laboratory Account | dansom |
| Simulated Target IP | 10.0.2.15 |
| Evidence Format | Plain-text log files |
| Integrity Algorithm | SHA-256 |
| Common Investigation Timezone | UTC |

The laboratory used synthetic security records.

The privileged commands contained in the log files were not executed against the operating system.

The destination address `203.0.113.50` belongs to the TEST-NET-3 documentation address range and represents a simulated external destination.

---

## 5. Investigation Methodology

The investigation followed a structured analytical workflow:

```mermaid
flowchart TD
    A[Prepare synthetic evidence] --> B[Establish SHA-256 baseline]
    B --> C[Analyse authentication events]
    C --> D[Identify suspicious source IP]
    D --> E[Identify session identifier]
    E --> F[Correlate privileged activity]
    E --> G[Correlate network activity]
    F --> H[Normalise timestamps]
    G --> H
    H --> I[Generate unified timeline]
    I --> J[Verify original evidence integrity]
    J --> K[Classify suspicious activity]
    K --> L[Document findings and limitations]
```

This methodology prioritised evidence preservation, structured analysis, corroboration and defensible investigative conclusions.

---

## 6. Laboratory Directory Preparation

The investigation workspace was created using:

```bash
mkdir -p ~/security-labs/day18-event-correlation

cd ~/security-labs/day18-event-correlation
```

The directory provided an isolated workspace for the synthetic evidence files and derived investigative artifacts.

---

## 7. Evidence Source 1 — Authentication Log

The authentication log contained six simulated authentication events.

### Evidence creation

```bash
cat > authentication.log <<'EOF'
2026-12-06T14:00:01Z FAILED admin 192.168.1.50 -
2026-12-06T14:00:05Z FAILED admin 192.168.1.50 -
2026-12-06T14:00:09Z FAILED root 192.168.1.50 -
2026-12-06T14:00:15Z SUCCESS admin 192.168.1.50 S101
2026-12-06T14:01:00Z SUCCESS student 192.168.1.20 S102
2026-12-06T14:05:00Z FAILED admin 192.168.1.30 -
EOF
```

### Authentication log structure

| Field | Description |
|---|---|
| Field 1 | Event timestamp |
| Field 2 | Authentication result |
| Field 3 | Username |
| Field 4 | Source IP address |
| Field 5 | Session identifier |

A hyphen in the session identifier field indicates that no session identifier was assigned in the simulated record.

All authentication timestamps were already expressed in UTC.

---

## 8. Evidence Source 2 — Privileged Activity Log

The privileged activity log contained three simulated command records.

### Evidence creation

```bash
cat > privilege.log <<'EOF'
2026-12-06T15:02:10+01:00 admin S101 sudo cat /etc/shadow
2026-12-06T15:03:20+01:00 student S102 sudo apt update
2026-12-06T15:04:30+01:00 admin S101 sudo chmod 777 /etc/ssh/sshd_config
EOF
```

### Privileged activity log structure

| Field | Description |
|---|---|
| Field 1 | Event timestamp |
| Field 2 | Username |
| Field 3 | Session identifier |
| Remaining fields | Recorded command |

The timestamps were expressed in UTC+1.

The log records command activity but does not contain execution results, exit statuses or command output.

---

## 9. Evidence Source 3 — Network Activity Log

The network log contained three simulated network events.

### Evidence creation

```bash
cat > network.log <<'EOF'
2026-12-06T09:00:15-05:00 INBOUND 192.168.1.50 10.0.2.15 22 S101
2026-12-06T09:01:00-05:00 INBOUND 192.168.1.20 10.0.2.15 22 S102
2026-12-06T09:06:00-05:00 OUTBOUND 10.0.2.15 203.0.113.50 443 S101
EOF
```

### Network log structure

| Field | Description |
|---|---|
| Field 1 | Event timestamp |
| Field 2 | Network direction |
| Field 3 | Source IP address |
| Field 4 | Destination IP address |
| Field 5 | Destination port |
| Field 6 | Session identifier |

The timestamps were expressed in UTC−5.

The network records did not include packet contents, transferred byte counts, transport connection state or application-layer protocol confirmation.

---

## 10. Evidence Acquisition and Integrity Preservation

Before analysing the log files, I established a SHA-256 integrity baseline.

### Command executed

```bash
sha256sum authentication.log privilege.log network.log > SHA256SUMS.txt
```

### Command explanation

- `sha256sum` calculates SHA-256 fingerprints from file contents.
- The three filenames identify the evidence sources.
- The `>` operator redirects the generated fingerprints into a checksum manifest.

The manifest provides a reference against which subsequent file integrity can be checked.

### Initial integrity verification

```bash
sha256sum -c SHA256SUMS.txt
```

### Actual output

```text
authentication.log: OK
privilege.log: OK
network.log: OK
```

All three files matched their recorded SHA-256 fingerprints.

The individual hexadecimal fingerprints were not included in the submitted terminal transcript. They remain available in the generated checksum manifest.

---

## 11. Evidence Inventory

### Command executed

```bash
wc -l authentication.log privilege.log network.log
```

### Actual output

```text
  6 authentication.log
  3 privilege.log
  3 network.log
 12 total
```

### File inventory command

```bash
ls -lh
```

### Actual output

```text
total 16K
-rw-rw-r-- 1 dansom dansom 243 Dec  6 20:19 SHA256SUMS.txt
-rw-rw-r-- 1 dansom dansom 303 Dec  6 20:07 authentication.log
-rw-rw-r-- 1 dansom dansom 197 Dec  6 20:08 network.log
-rw-rw-r-- 1 dansom dansom 186 Dec  6 20:08 privilege.log
```

### Evidence register

| Evidence ID | Filename | Records | Size |
|---|---|---:|---:|
| SOC-005-E001 | authentication.log | 6 | 303 bytes |
| SOC-005-E002 | privilege.log | 3 | 186 bytes |
| SOC-005-E003 | network.log | 3 | 197 bytes |
| SOC-005-E004 | SHA256SUMS.txt | N/A | 243 bytes |

The combined original log data consisted of 686 bytes and 12 security records.

---

## 12. Evidence Permission Assessment

The evidence files had the following permissions:

```text
-rw-rw-r--
```

This corresponds to octal permission mode `0664`.

| Permission category | Access |
|---|---|
| Owner | Read and write |
| Group | Read and write |
| Others | Read |

The permissions indicate that the owner and group have write access at the file-permission level.

Consequently, SHA-256 verification alone does not prevent evidence modification.

For this controlled laboratory, the original permissions were retained, and the investigation was conducted using read-only analytical operations against the evidence files.

In a production forensic environment, stronger evidence protection, controlled access, trusted checksum storage and formal chain-of-custody procedures would be required.

---

## 13. Authentication Log Analysis

The authentication records were examined using:

```bash
cat authentication.log
```

Failed authentication events were extracted using:

```bash
grep 'FAILED' authentication.log
```

### Actual output

```text
2026-12-06T14:00:01Z FAILED admin 192.168.1.50 -
2026-12-06T14:00:05Z FAILED admin 192.168.1.50 -
2026-12-06T14:00:09Z FAILED root 192.168.1.50 -
2026-12-06T14:05:00Z FAILED admin 192.168.1.30 -
```

### Failed authentication count

```bash
grep -c 'FAILED' authentication.log
```

### Actual output

```text
4
```

The `-c` option instructs `grep` to return the number of matching lines.

---

## 14. Successful Authentication Analysis

Successful authentication events were extracted using:

```bash
grep 'SUCCESS' authentication.log
```

### Actual output

```text
2026-12-06T14:00:15Z SUCCESS admin 192.168.1.50 S101
2026-12-06T14:01:00Z SUCCESS student 192.168.1.20 S102
```

### Successful authentication findings

| Username | Source IP | Session ID | UTC Time |
|---|---|---|---|
| admin | 192.168.1.50 | S101 | 14:00:15 |
| student | 192.168.1.20 | S102 | 14:01:00 |

Two successful authentication events were identified.

---

## 15. Authentication Failure Rate

The authentication failure rate was calculated using:

```text
Failure Rate = (Failed Attempts / Total Attempts) × 100
```

Applying the observed values:

```text
Failure Rate = (4 / 6) × 100

Failure Rate = 66.67%
```

### Authentication statistics

| Metric | Result |
|---|---:|
| Total authentication attempts | 6 |
| Failed attempts | 4 |
| Successful attempts | 2 |
| Failure rate | 66.67% |
| Success rate | 33.33% |

A high authentication failure rate does not independently establish malicious activity.

The number of attempts, timing, targeted accounts, source addresses, authentication outcomes and subsequent activity must also be considered.

---

## 16. Source IP Aggregation Using Bash

To identify the source IP addresses associated with failed authentication attempts, I executed:

```bash
awk '$2 == "FAILED" {print $4}' authentication.log | sort | uniq -c | sort -nr
```

### Actual output

```text
      3 192.168.1.50
      1 192.168.1.30
```

### Pipeline explanation

| Component | Function |
|---|---|
| `awk` | Processes structured text records |
| `$2 == "FAILED"` | Selects records whose second field is FAILED |
| `{print $4}` | Extracts the source IP address |
| `sort` | Groups identical IP addresses together |
| `uniq -c` | Counts consecutive identical entries |
| `sort -nr` | Sorts counts numerically in descending order |

### Findings

| Source IP | Failed attempts | Percentage of failures |
|---|---:|---:|
| 192.168.1.50 | 3 | 75% |
| 192.168.1.30 | 1 | 25% |

The source IP address `192.168.1.50` was selected for further investigation because it accounted for the highest number of authentication failures and subsequently recorded successful authentication.

---

## 17. Composite-key Aggregation

Counting source IP addresses independently does not reveal which accounts were targeted by each source.

To preserve this relationship, I executed:

```bash
awk '$2 == "FAILED" {print $4, $3}' authentication.log | sort | uniq -c | sort -nr
```

### Submitted terminal output

```text
      2 192.168.1.50 admin
      1 192.168.1.50 root
```

The submitted output omitted the final combination involving `192.168.1.30`.

Based on the original authentication records, the complete aggregation should contain the following combinations.

| Source IP | Username | Failed attempts |
|---|---|---:|
| 192.168.1.50 | admin | 2 |
| 192.168.1.50 | root | 1 |
| 192.168.1.30 | admin | 1 |

The third combination is supported by the original evidence, although it was not visible in the submitted aggregation output.

### Security relevance

Composite-key aggregation preserves relationships between investigative attributes.

Instead of counting only source IP addresses, it allows an analyst to count combinations such as:

- Source IP and username.
- Source IP and destination port.
- Username and authentication result.
- Hostname and process name.
- Session identifier and event type.

This technique is applicable to Bash, Python dictionaries, SQL queries and SIEM platforms.

---

## 18. Preliminary Suspicious Authentication Pattern

The following events were associated with source IP address `192.168.1.50`.

| UTC Time | Username | Result |
|---|---|---|
| 14:00:01 | admin | FAILED |
| 14:00:05 | admin | FAILED |
| 14:00:09 | root | FAILED |
| 14:00:15 | admin | SUCCESS |

Three failed authentication attempts occurred before successful authentication within a 14-second window.

The successful authentication was associated with session identifier `S101`.

Possible explanations included:

- Legitimate password-entry mistakes.
- Automated authentication attempts.
- Credential guessing.
- Unauthorised account access.
- Misconfigured authentication processes.

The authentication records alone were insufficient to confirm any specific explanation.

---

## 19. Event Correlation Fundamentals

Event correlation involves identifying meaningful relationships between records from different evidence sources.

Common correlation attributes include:

| Attribute | Investigative relevance |
|---|---|
| Timestamp | Establishes temporal relationships |
| Source IP | Associates network activity with a source address |
| Username | Identifies the account involved |
| Process ID | Associates activity with a process |
| Session ID | Associates events with a particular session |
| Hostname | Identifies the system involved |

For this investigation, the session identifier served as the primary cross-source correlation key.

```mermaid
flowchart TD
    A[Authentication Log] --> D[Session S101]
    B[Privilege Log] --> D
    C[Network Log] --> D
    D --> E[Correlated Investigation Findings]
```

Session identifiers provide stronger correlation than timestamps alone, provided they are reliably generated and consistently assigned across the relevant systems.

---

## 20. Cross-source Correlation — Session S101

To identify all records explicitly associated with session S101, I executed:

```bash
grep -w 'S101' authentication.log privilege.log network.log
```

### Actual output

```text
authentication.log:2026-12-06T14:00:15Z SUCCESS admin 192.168.1.50 S101
privilege.log:2026-12-06T15:02:10+01:00 admin S101 sudo cat /etc/shadow
privilege.log:2026-12-06T15:04:30+01:00 admin S101 sudo chmod 777 /etc/ssh/sshd_config
network.log:2026-12-06T09:00:15-05:00 INBOUND 192.168.1.50 10.0.2.15 22 S101
network.log:2026-12-06T09:06:00-05:00 OUTBOUND 10.0.2.15 203.0.113.50 443 S101
```

### Command explanation

The `-w` option instructs `grep` to match whole words.

This reduces unintended matches involving longer identifiers such as `S1010`.

Five records were explicitly associated with session S101 across the three evidence sources.

---

## 21. Cross-source Correlation — Session S102

A second session was examined for comparison.

```bash
grep -w 'S102' authentication.log privilege.log network.log
```

### Actual output

```text
authentication.log:2026-12-06T14:01:00Z SUCCESS student 192.168.1.20 S102
privilege.log:2026-12-06T15:03:20+01:00 student S102 sudo apt update
network.log:2026-12-06T09:01:00-05:00 INBOUND 192.168.1.20 10.0.2.15 22 S102
```

Three records were explicitly associated with session S102.

The session involved successful authentication, an inbound network event and a recorded package-update command.

The available evidence indicated a lower investigative priority than S101. However, a single observed session is insufficient to establish a reliable normal behavioural baseline.

---

## 22. Privileged Command Analysis

### 22.1 Potential credential access

The following command was recorded against session S101:

```bash
sudo cat /etc/shadow
```

The `/etc/shadow` file contains password hashes and account password-related information on Linux systems.

Unauthorised access to this file could expose sensitive credential material.

However, the privileged activity log did not establish:

- Whether sudo authentication succeeded.
- Whether the command executed successfully.
- Whether the file contents were displayed.
- Whether credential material was copied or transferred.

The event was classified as suspicious credential-access activity requiring further investigation.

### 22.2 Potential security configuration modification

The second privileged command recorded against S101 was:

```bash
sudo chmod 777 /etc/ssh/sshd_config
```

Permission mode `0777` grants read, write and execute permissions to the owner, group and others at the file-permission level.

If successful, the command could weaken the protection of a sensitive SSH configuration file.

However, the available records did not confirm that the permission modification succeeded.

Additional filesystem metadata and audit evidence would be required.

### 22.3 Comparative administrative activity

Session S102 contained the following command:

```bash
sudo apt update
```

This is commonly associated with updating package repository metadata.

The recorded command was less suspicious in the context of the available evidence, although its authorisation and execution outcome were not independently verified.

---

## 23. Network Activity Analysis

### Session S101 inbound event

```text
INBOUND 192.168.1.50 10.0.2.15 22 S101
```

| Attribute | Value |
|---|---|
| Source IP | 192.168.1.50 |
| Destination IP | 10.0.2.15 |
| Destination port | 22 |
| Direction | Inbound |
| Session ID | S101 |

Port 22 is commonly associated with SSH.

The network event was consistent with the simulated authentication activity.

### Session S101 outbound event

```text
OUTBOUND 10.0.2.15 203.0.113.50 443 S101
```

| Attribute | Value |
|---|---|
| Source IP | 10.0.2.15 |
| Destination IP | 203.0.113.50 |
| Destination port | 443 |
| Direction | Outbound |
| Session ID | S101 |

Port 443 is commonly associated with HTTPS.

However, a destination port does not independently establish the application-layer protocol or the contents of a network transfer.

The outbound event was considered relevant because it occurred after the suspicious privileged command records and shared the same session identifier.

Data exfiltration was not confirmed.

---

## 24. Comparative Session Assessment

| Attribute | Session S101 | Session S102 |
|---|---|---|
| Username | admin | student |
| Source IP | 192.168.1.50 | 192.168.1.20 |
| Preceding failures from source | 3 | 0 |
| Successful authentication records | 1 | 1 |
| Privileged command records | 2 | 1 |
| Inbound network records | 1 | 1 |
| Outbound network records | 1 | 0 |
| Explicitly correlated records | 5 | 3 |
| Investigative priority | High | Lower |

Session S101 was prioritised because of the combined authentication pattern, sensitive privileged commands and subsequent outbound network activity.

The absence of additional events for S102 does not prove that no other activity occurred.

---

## 25. Timestamp Normalisation

The three evidence sources used different timezone representations.

| Evidence source | Timezone |
|---|---|
| authentication.log | UTC |
| privilege.log | UTC+1 |
| network.log | UTC−5 |

Comparing timestamps without accounting for their offsets could produce an incorrect investigation timeline.

The normalisation principle is:

```text
UTC Time = Local Time − UTC Offset
```

Examples from the investigation:

```text
15:02:10 UTC+1 = 14:02:10 UTC

09:06:00 UTC−5 = 14:06:00 UTC
```

Timestamp normalisation also needs to account for calendar date rollover.

For example:

```text
2026-12-06 00:35:00 UTC+1
```

Converts to:

```text
2026-12-05 23:35:00 UTC
```

---

## 26. Linux Date Command for Timestamp Conversion

The GNU `date` utility can convert timestamps containing explicit timezone offsets.

The following command was introduced during the laboratory:

```bash
date -u -d '2026-12-06T15:02:10+01:00' '+%Y-%m-%dT%H:%M:%SZ'
```

Expected result:

```text
2026-12-06T14:02:10Z
```

### Command components

| Component | Description |
|---|---|
| `date` | Processes date and time information |
| `-u` | Uses UTC for output |
| `-d` | Interprets the supplied date string |
| `%Y` | Four-digit year |
| `%m` | Month |
| `%d` | Day |
| `%H` | Hour in 24-hour format |
| `%M` | Minute |
| `%S` | Second |
| `Z` | Literal UTC timezone designator |

The separate conversion commands were introduced as practice exercises. Their individual outputs were not submitted.

Successful timestamp conversion was demonstrated through the integrated Bash automation.

---

## 27. Automated Investigation Timeline Generation

To eliminate repetitive manual timestamp conversion, I executed the following Bash automation directly in the terminal.

```bash
for logfile in authentication.log privilege.log network.log
do
    while read -r timestamp event
    do
        utc=$(date -u -d "$timestamp" '+%Y-%m-%dT%H:%M:%SZ')
        printf '%s | %s | %s\n' "$utc" "$logfile" "$event"
    done < "$logfile"
done | sort | tee timeline-utc.txt
```

The automation processes all three log files, normalises their timestamps, retains their source filenames, sorts the events chronologically and generates a unified investigation timeline.

---

## 28. Bash Automation — Code Explanation

### Outer loop

```bash
for logfile in authentication.log privilege.log network.log
```

The `for` loop iterates through the three evidence files.

During each iteration, the variable `logfile` contains the current filename.

### Inner loop

```bash
while read -r timestamp event
```

The `while` loop reads each record from the current log file.

The first whitespace-delimited field is assigned to `timestamp`, while the remaining event information is assigned to `event`.

The `-r` option prevents backslashes from being interpreted as escape characters by `read`.

### Command substitution

```bash
utc=$(date -u -d "$timestamp" '+%Y-%m-%dT%H:%M:%SZ')
```

The expression `$(...)` performs command substitution.

It captures the output of the `date` command and assigns it to the variable `utc`.

### Structured output

```bash
printf '%s | %s | %s\n' "$utc" "$logfile" "$event"
```

The `printf` command produces a structured record containing:

```text
Normalised Timestamp | Source Filename | Event Details
```

### Input redirection

```bash
done < "$logfile"
```

The `<` operator redirects the contents of the current evidence file into the inner loop.

### Chronological sorting

```bash
done | sort
```

The combined records are passed to `sort`.

Because the normalised timestamps use a consistent year-month-day-hour-minute-second format in UTC, lexical sorting places these records in chronological order.

Records with identical timestamps are ordered by the remaining text and not necessarily by their actual sequence of occurrence.

### Timeline preservation

```bash
tee timeline-utc.txt
```

The `tee` command displays the generated timeline in the terminal while simultaneously writing it to a file.

This creates a separate analytical artifact without rewriting the original evidence files.

---

## 29. Automated Timeline Processing Architecture

The automation represents a simplified Extract, Transform and Load workflow.

```mermaid
flowchart TD
    A[Authentication Log] --> D[Extract Records]
    B[Privilege Log] --> D
    C[Network Log] --> D
    D --> E[Parse Timestamp and Event]
    E --> F[Convert Timestamp to UTC]
    F --> G[Attach Source Filename]
    G --> H[Sort Chronologically]
    H --> I[Write Timeline with tee]
    I --> J[timeline-utc.txt]
```

| Stage | Operation |
|---|---|
| Extract | Read the original security records |
| Transform | Normalise timestamps and structure the records |
| Load | Write the unified timeline to an analytical output file |

This approach demonstrates foundational concepts used in log ingestion, security automation and SIEM processing.

---

## 30. Complete Reconstructed Investigation Timeline

The automation generated the following actual output:

```text
2026-12-06T14:00:01Z | authentication.log | FAILED admin 192.168.1.50 -
2026-12-06T14:00:05Z | authentication.log | FAILED admin 192.168.1.50 -
2026-12-06T14:00:09Z | authentication.log | FAILED root 192.168.1.50 -
2026-12-06T14:00:15Z | authentication.log | SUCCESS admin 192.168.1.50 S101
2026-12-06T14:00:15Z | network.log | INBOUND 192.168.1.50 10.0.2.15 22 S101
2026-12-06T14:01:00Z | authentication.log | SUCCESS student 192.168.1.20 S102
2026-12-06T14:01:00Z | network.log | INBOUND 192.168.1.20 10.0.2.15 22 S102
2026-12-06T14:02:10Z | privilege.log | admin S101 sudo cat /etc/shadow
2026-12-06T14:03:20Z | privilege.log | student S102 sudo apt update
2026-12-06T14:04:30Z | privilege.log | admin S101 sudo chmod 777 /etc/ssh/sshd_config
2026-12-06T14:05:00Z | authentication.log | FAILED admin 192.168.1.30 -
2026-12-06T14:06:00Z | network.log | OUTBOUND 10.0.2.15 203.0.113.50 443 S101
```

All 12 original records were represented in the generated timeline.

---

## 31. Timeline Completeness Verification

The generated timeline was checked using:

```bash
wc -l timeline-utc.txt
```

### Actual output

```text
12 timeline-utc.txt
```

### Completeness assessment

| Source | Records |
|---|---:|
| Authentication log | 6 |
| Privilege log | 3 |
| Network log | 3 |
| Expected timeline records | 12 |
| Actual timeline records | 12 |
| Record completeness | 100% |

The output count matched the combined input count.

The timeline contents were also reviewed against the original records to confirm that all events were represented.

---

## 32. Session-specific Timeline Extraction

To isolate the normalised records explicitly associated with session S101, I executed:

```bash
grep -w 'S101' timeline-utc.txt
```

### Actual output

```text
2026-12-06T14:00:15Z | authentication.log | SUCCESS admin 192.168.1.50 S101
2026-12-06T14:00:15Z | network.log | INBOUND 192.168.1.50 10.0.2.15 22 S101
2026-12-06T14:02:10Z | privilege.log | admin S101 sudo cat /etc/shadow
2026-12-06T14:04:30Z | privilege.log | admin S101 sudo chmod 777 /etc/ssh/sshd_config
2026-12-06T14:06:00Z | network.log | OUTBOUND 10.0.2.15 203.0.113.50 443 S101
```

The five extracted records establish the recorded sequence of activities explicitly associated with S101.

The preceding failed authentication events were not included because they had no session identifier.

---

## 33. Reconstructed Suspicious Activity Sequence

| UTC Time | Observed activity | Correlation basis |
|---|---|---|
| 14:00:01 | Failed admin authentication | Source IP |
| 14:00:05 | Failed admin authentication | Source IP |
| 14:00:09 | Failed root authentication | Source IP |
| 14:00:15 | Successful admin authentication | S101 |
| 14:00:15 | Inbound network event to port 22 | S101 |
| 14:02:10 | Recorded command targeting `/etc/shadow` | S101 |
| 14:04:30 | Recorded SSH configuration permission modification command | S101 |
| 14:06:00 | Outbound network event to port 443 | S101 |

### Investigation timing

| Measurement | Duration |
|---|---|
| First authentication failure to successful authentication | 14 seconds |
| Successful authentication to credential-access command | 1 minute 55 seconds |
| Successful authentication to permission modification command | 4 minutes 15 seconds |
| Successful authentication to outbound network event | 5 minutes 45 seconds |
| First authentication failure to final associated network event | 5 minutes 59 seconds |

The successful authentication and inbound network event shared the same timestamp.

The available timestamp precision does not establish which of those two records occurred first.

---

## 34. Investigation Relationship Diagram

```mermaid
flowchart TD
    A[Source IP 192.168.1.50] --> B[Three Failed Authentication Attempts]
    A --> C[Successful Admin Authentication]
    C --> D[Session S101]
    D --> E[Inbound Network Event Port 22]
    D --> F[Recorded Credential Access Command]
    D --> G[Recorded SSH Permission Modification Command]
    D --> H[Outbound Network Event Port 443]
    H --> I[Simulated Destination 203.0.113.50]
```

The failed authentication events are contextually associated through the source IP address.

The remaining five records are explicitly correlated through the shared session identifier.

The diagram represents recorded relationships and does not establish a confirmed attack chain.

---

## 35. Preliminary MITRE ATT&CK Mapping

The observed activities were compared with potentially relevant MITRE ATT&CK techniques.

| Observed activity | Technique ID | Potential technique |
|---|---|---|
| Repeated authentication failures | T1110 | Brute Force |
| Potential unauthorised use of an authenticated account | T1078 | Valid Accounts |
| Command targeting `/etc/shadow` | T1003.008 | OS Credential Dumping: /etc/passwd and /etc/shadow |
| Command attempting to modify Linux file permissions | T1222.002 | Linux and Mac File and Directory Permissions Modification |

These mappings describe possible adversarial behaviour if the activities were unauthorised.

They do not establish that the techniques were successfully executed or that an attacker was present.

The outbound network event was not mapped to a confirmed exfiltration technique because the available evidence did not establish the nature or contents of any transferred data.

---

## 36. Incident Classification

### Classification decision

**Suspicious activity requiring further investigation.**

The classification was based on the combined presence of:

- Repeated authentication failures.
- Authentication attempts involving multiple accounts.
- Successful authentication from the same source IP.
- Sensitive privileged command records.
- Subsequent outbound network activity.
- A common session identifier linking post-authentication records.

The combined indicators justified escalation for further investigation.

However, the available evidence was insufficient to establish a confirmed security compromise.

---

## 37. Severity and Confidence Assessment

| Assessment dimension | Rating |
|---|---|
| Incident classification | Suspicious activity |
| Potential severity | High |
| Investigative priority | High |
| Confidence that further investigation is warranted | High |
| Confidence that compromise occurred | Insufficient evidence |
| Confirmed credential theft | No |
| Confirmed configuration modification | No |
| Confirmed data exfiltration | No |
| Incident status | Further investigation required |

The severity assessment reflects the potential consequences if the recorded activities were unauthorised and successfully executed.

Potential consequences could include exposure of password hashes, weakened SSH configuration protection and unauthorised information transfer.

The severity rating is preliminary because asset criticality, command outcomes, user authorisation and actual business impact were not established.

---

## 38. Evidence versus Inference

One of the most important lessons from this investigation was the distinction between observations, inferences and confirmed conclusions.

| Evidence | Supported observation | Possible inference | Unconfirmed conclusion |
|---|---|---|---|
| Authentication failures | Failed attempts were recorded | Credential guessing | Brute-force attack |
| Successful authentication | An account authenticated successfully | Unauthorised account use | Account compromise |
| `/etc/shadow` command | Sensitive file-access command recorded | Credential collection | Successful credential theft |
| `chmod 777` command | Permission modification command recorded | Security configuration weakening | Successful permission modification |
| Outbound network event | External destination and port recorded | Possible information transfer | Data exfiltration |

An investigator must avoid presenting possible explanations as established facts.

Temporal relationships and shared identifiers strengthen investigative hypotheses, but successful outcomes and malicious intent require corroborating evidence.

---

## 39. Additional Evidence Requirements

The following evidence would be useful in a real-world investigation.

### Credential access verification

- Linux audit records.
- Sudo authentication and execution records.
- Command exit statuses.
- Terminal session recordings.
- Endpoint file-access telemetry.

### File permission modification verification

Current permissions could be examined using read-only commands such as:

```bash
stat /etc/ssh/sshd_config
```

```bash
ls -l /etc/ssh/sshd_config
```

Historical metadata baselines and audit records would also be required to establish whether and when a modification occurred.

### Network transfer verification

- Packet capture evidence.
- Network flow records.
- Firewall and proxy logs.
- Endpoint network telemetry.
- Data loss prevention records.
- Transferred byte counts.
- Application-layer protocol information.

Encrypted network traffic may prevent direct examination of transferred content without appropriate additional evidence.

### Account authorisation verification

- Account ownership information.
- Approved administrative activity records.
- Authentication method and MFA records.
- Source device identification.
- User confirmation.
- Historical behavioural baselines.

These were proposed investigative actions and were not executed as part of this synthetic laboratory.

---

## 40. Final Evidence Integrity Verification

After completing the timeline reconstruction, I verified the original evidence files again.

### Command executed

```bash
sha256sum -c SHA256SUMS.txt
```

### Actual output

```text
authentication.log: OK
privilege.log: OK
network.log: OK
```

### Integrity verification results

| Evidence file | Initial verification | Final verification |
|---|---|---|
| authentication.log | PASS | PASS |
| privilege.log | PASS | PASS |
| network.log | PASS | PASS |

All three original evidence files matched their established checksum baseline after the investigation.

This establishes content consistency relative to the recorded manifest at the verification points.

It does not independently establish the authenticity of the synthetic records or prove that temporary modifications never occurred between verification points.

---

## 41. Derived Investigative Artifact

The generated investigation timeline was assigned the following evidence reference:

| Attribute | Details |
|---|---|
| Artifact ID | SOC-005-A001 |
| Filename | timeline-utc.txt |
| Artifact type | Derived investigative timeline |
| Source records | 12 |
| Timezone | UTC |
| Source evidence | SOC-005-E001, E002 and E003 |
| Generation method | Bash automation |
| Completeness verification | Passed |
| Independent SHA-256 baseline | Pending at laboratory completion |

The timeline is an analytical artifact derived from the original evidence.

It does not replace the original logs, which retain their original timestamp representations.

---

## 42. Laboratory Limitations

The following limitations were identified:

1. All security records were synthetic.
2. The dataset contained only 12 events.
3. The session identifiers were assumed to be reliable.
4. The privileged activity records did not contain command outcomes.
5. No filesystem metadata confirmed the proposed SSH configuration permission change.
6. No packet capture or network payload evidence was available.
7. No transferred byte counts were provided.
8. Account ownership and authorisation were not independently verified.
9. Clock synchronisation between evidence sources was not independently established.
10. The Bash automation did not implement comprehensive malformed timestamp handling.
11. The automation did not preserve original timestamps within the derived output, although the original logs were retained.
12. Records with identical timestamps could not be ordered definitively.
13. The original evidence files remained writable at the file-permission level.
14. The checksum manifest was not digitally signed or independently authenticated.
15. The generated timeline did not yet have its own checksum manifest at laboratory completion.
16. The submitted composite-key aggregation output was incomplete.
17. No formal chain-of-custody procedure was implemented.

These limitations were considered when developing the final investigative conclusions.

---

## 43. Future Automation Improvements

The Bash timeline generator successfully processed the controlled dataset.

A more robust implementation could introduce:

- Input file existence and readability checks.
- Timestamp validation.
- Error handling for failed conversions.
- Preservation of original timestamps.
- Original source line numbers.
- Structured CSV or JSON output.
- Explicit handling of identical timestamps.
- Automatic SHA-256 verification before processing.
- Automatic hashing of derived artifacts.
- Session-based filtering.
- Command-line arguments.
- Automated incident summary generation.
- Python-based implementation with unit testing.
- Integration with SIEM platforms.

These are future improvements and were not implemented during this laboratory.

---

## 44. Skills Demonstrated

| Skill category | Demonstrated capability |
|---|---|
| Linux Administration | File handling, permissions and command-line operations |
| Bash Scripting | Nested loops, variables and command substitution |
| Text Processing | grep, awk, sort and uniq |
| Digital Forensics | Evidence inventory and SHA-256 verification |
| SOC Analysis | Authentication monitoring and suspicious event identification |
| Network Security | Source and destination IP analysis |
| Event Correlation | Session-based cross-source investigation |
| Security Automation | Automated timestamp normalisation |
| Timeline Analysis | Chronological event reconstruction |
| Incident Triage | Investigative prioritisation |
| Threat Analysis | Preliminary MITRE ATT&CK mapping |
| Report Writing | Evidence-based findings and limitations |

---

## 45. Assessment Record

The following scores were recorded during the guided learning session.

| Assessment | Score |
|---|---:|
| Active recall | 22/40 |
| Evidence acquisition | 20/20 |
| Authentication investigation | 49/50 |
| Cross-source correlation | 48/50 |
| Automated timeline reconstruction | 50/50 |
| Final incident classification | 16/30 |
| Total | 205/240 |

**Overall guided assessment score: 85.42%.**

A separate corrective timestamp assessment was scored at 15/20, equivalent to 75%.

The assessment demonstrated strong practical command execution while identifying areas requiring further development:

- Manual timezone conversion.
- Investigative confidence assessment.
- Distinguishing recorded commands from successful execution.
- Distinguishing suspicious network activity from confirmed data exfiltration.

These scores represent guided learning assessments rather than standardised professional certification examinations.

---

## 46. Final Investigation Statistics

| Metric | Result |
|---|---:|
| Original evidence sources | 3 |
| Total security records | 12 |
| Authentication records | 6 |
| Failed authentication attempts | 4 |
| Successful authentication attempts | 2 |
| Authentication failure rate | 66.67% |
| Unique source IPs in authentication records | 3 |
| Unique targeted usernames in failed records | 2 |
| Privileged command records | 3 |
| Network activity records | 3 |
| Sessions investigated | 2 |
| Records explicitly associated with S101 | 5 |
| Contextually associated preceding failures | 3 |
| Suspicious sessions identified | 1 |
| Confirmed compromises | 0 |
| Timezone representations normalised | 3 |
| Generated timeline records | 12 |
| Timeline completeness | 100% |
| Original evidence files passing final verification | 3/3 |

---

## 47. Personal Reflection

This laboratory helped me understand how different security records can be combined to reconstruct a broader picture of suspicious activity.

Previously, I analysed authentication logs, network traffic and filesystem metadata individually. In this investigation, I brought these concepts together by using session identifiers to correlate events across multiple evidence sources.

I also learned how Bash automation can simplify an investigation by converting timestamps from different timezones and arranging the records chronologically.

One of my most important learning points was understanding that a recorded command does not necessarily prove successful execution.

Initially, I assumed that the privileged commands and subsequent outbound network activity conclusively established credential access, permission modification and information transfer. Further examination showed that these conclusions required additional supporting evidence.

This reinforced the importance of separating observations from assumptions and ensuring that investigative conclusions do not exceed the available evidence.

I intend to continue developing my ability to automate security investigations while strengthening my independent technical reasoning and evidence interpretation.

---

## 48. Professional Security Relevance

The techniques demonstrated in this laboratory are applicable to:

- Security Operations Centre investigations.
- Authentication monitoring.
- Insider threat investigations.
- Digital forensic analysis.
- Incident response.
- Linux security monitoring.
- Threat hunting.
- Security log engineering.
- SIEM event correlation.
- Security automation.
- Cloud security investigations.
- DevSecOps monitoring and incident management.

Understanding these underlying principles provides a foundation for working with platforms such as Splunk, Wazuh, Elastic Security and Microsoft Sentinel.

---

## 49. Repository Structure

The intended portfolio structure for this laboratory is:

```text
case-005-event-correlation/
├── README.md
├── evidence/
│   ├── authentication.log
│   ├── privilege.log
│   ├── network.log
│   └── SHA256SUMS.txt
└── analysis/
    ├── timeline-utc.txt
    └── SHA256SUMS.txt
```

The analysis checksum manifest is a recommended preservation artifact to be generated during repository preparation.

The original evidence manifest uses filenames relative to the evidence directory.

The repository structure is proposed and publication is not yet verified.

---

## 50. Further Reading

- GNU Coreutils documentation: https://www.gnu.org/software/coreutils/manual/
- GNU Bash Reference Manual: https://www.gnu.org/software/bash/manual/
- GNU Grep documentation: https://www.gnu.org/software/grep/manual/
- GNU Awk documentation: https://www.gnu.org/software/gawk/manual/
- MITRE ATT&CK: https://attack.mitre.org/
- RFC 5737 — IPv4 Address Blocks Reserved for Documentation: https://www.rfc-editor.org/rfc/rfc5737

---

## 51. Conclusion

This laboratory successfully demonstrated multi-source security event correlation, automated timestamp normalisation, investigation timeline reconstruction and evidence integrity verification.

Using Linux command-line utilities and Bash automation, I processed 12 simulated security events across three evidence sources and identified a suspicious session requiring further investigation.

The investigation demonstrated how authentication records, privileged command activity and network events can be correlated to support incident triage.

Although the observed activities justified high investigative priority, the available evidence did not establish a confirmed compromise.

All original log files passed final SHA-256 verification, demonstrating content consistency with the established evidence baseline.

This laboratory represents another practical milestone in my Cybersecurity and DevSecOps mastery programme, particularly in SOC analysis, digital investigations, Linux administration and security automation.

---

**Author:** Femi Daniel Somuyiwa

**Learning Track:** Cybersecurity & DevSecOps Mastery Programme

**Lab Reference:** SOC-005

**Day:** 18

**Status:** Core investigation completed

**Disclaimer:** This laboratory was conducted using synthetic security records in a controlled learning environment. No real system was compromised, and the privileged commands recorded in the simulated logs were not executed against the operating system.
