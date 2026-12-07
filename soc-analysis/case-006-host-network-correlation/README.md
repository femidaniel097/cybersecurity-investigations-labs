# SOC-006 — Integrated Network and Host Security Investigation

## 1. Project Overview

This laboratory demonstrates the investigation and correlation of live network connections with their associated Linux processes, executable files, user accounts, file descriptors and process ancestry.

The investigation builds on previous exercises in Linux administration, network traffic analysis, digital evidence handling, SOC analysis and Bash automation.

Rather than relying exclusively on network addresses or application names, this laboratory establishes a relationship between network activity and host-level evidence through matching process identifiers, file descriptors and socket inodes.

A significant aspect of this investigation was encountering and resolving the volatility of live process evidence through automated evidence collection.

## 2. Laboratory Information

| Attribute | Details |
|---|---|
| Laboratory ID | SOC-006 |
| Learning Day | Day 19 |
| Date | 7 December 2026 |
| Investigator | Femi Daniel Somuyiwa |
| Category | SOC Analysis and Digital Investigations |
| Operating System | Ubuntu Linux |
| Virtualisation Platform | Oracle VirtualBox |
| Investigation Type | Live Host-Network Correlation |
| Difficulty | Intermediate |
| Assessment Score | 95% |
| Status | Completed |

## 3. Investigation Objectives

- Establish a host and network security baseline.
- Identify established TCP connections and listening sockets.
- Associate network connections with running processes.
- Investigate process identifiers and parent process identifiers.
- Identify executable paths and process owners.
- Examine Linux process file descriptors.
- Correlate kernel socket inodes with network connections.
- Investigate process ancestry.
- Understand the volatility of live digital evidence.
- Automate evidence collection using Bash.
- Preserve evidence using SHA-256 fingerprints.
- Classify network activity using corroborating evidence.

## 4. Investigation Environment

| Component | Observed Information |
|---|---|
| Hostname | dansom-VirtualBox |
| Investigating Account | dansom |
| User ID | 1000 |
| Local IPv4 Address | 10.0.2.15 |
| Network Environment | VirtualBox NAT laboratory |
| Shell | Bash |
| Controlled Application | curl |
| Test Destination | https://example.com/ |
| Time Zone | WAT (UTC+1) |

The investigation was conducted within a personal, authorised Linux laboratory. No unauthorised access, exploitation or destructive activity was performed.

## 5. Tools and Commands

| Tool | Investigative Purpose |
|---|---|
| date | Establish evidence collection timestamps |
| hostname | Identify the investigated host |
| whoami | Identify the investigating account |
| uptime | Examine system uptime and load |
| ss | Investigate network sockets |
| ps | Examine process information |
| pgrep | Search for running processes |
| readlink | Resolve symbolic links |
| ls | Examine process file descriptors |
| pstree | Investigate process ancestry |
| curl | Generate controlled network activity |
| grep | Filter relevant evidence |
| tee | Display and preserve command output |
| sha256sum | Establish and verify evidence integrity |
| Bash | Automate live evidence collection |

## 6. Investigation Methodology

The investigation followed this workflow:

```text
Establish Host Baseline
          |
          v
Identify Network Connections
          |
          v
Generate Controlled Network Activity
          |
          v
Identify Associated Process
          |
          v
Examine Executable and Process Owner
          |
          v
Investigate File Descriptors
          |
          v
Correlate Socket Inodes
          |
          v
Investigate Process Ancestry
          |
          v
Preserve Digital Evidence
          |
          v
Classify Observed Activity
```

## 7. Investigation Workspace

A dedicated laboratory directory was created to organise the investigation.

```bash
mkdir -p ~/security-labs/day19-host-network-correlation

cd ~/security-labs/day19-host-network-correlation
```

Working directory:

```text
/home/dansom/security-labs/day19-host-network-correlation
```

This separates investigation artifacts from unrelated system files and supports organised evidence management.

## 8. Establishing the Host-Network Baseline

Before generating controlled network activity, I collected information about the existing state of the host.

### Command Executed

```bash
{
    date -Is
    hostname
    whoami
    uptime
    echo "===== ESTABLISHED TCP CONNECTIONS ====="
    sudo ss -tnp state established
    echo "===== LISTENING SOCKETS ====="
    sudo ss -tulnp
} | tee host-network-baseline.txt
```

### Actual Output

```text
2026-12-07T22:39:19+01:00
dansom-VirtualBox
dansom
22:39:19 up 11 min, 1 user, load average: 0.00, 1.27, 1.48
===== ESTABLISHED TCP CONNECTIONS =====
Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
===== LISTENING SOCKETS =====
Netid State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
udp UNCONN 0 0 127.0.0.54:53 0.0.0.0:* users:(("systemd-resolve",pid=376,fd=18))
udp UNCONN 0 0 127.0.0.53%lo:53 0.0.0.0:* users:(("systemd-resolve",pid=376,fd=16))
udp UNCONN 0 0 127.0.0.1:323 0.0.0.0:* users:(("chronyd",pid=935,fd=4))
udp UNCONN 0 0 0.0.0.0:5353 0.0.0.0:* users:(("avahi-daemon",pid=778,fd=12))
udp UNCONN 0 0 [::1]:323 [::]:* users:(("chronyd",pid=935,fd=5))
udp UNCONN 0 0 [::]:5353 [::]:* users:(("avahi-daemon",pid=778,fd=13))
tcp LISTEN 0 4096 127.0.0.53%lo:53 0.0.0.0:* users:(("systemd-resolve",pid=376,fd=17))
tcp LISTEN 0 4096 127.0.0.54:53 0.0.0.0:* users:(("systemd-resolve",pid=376,fd=19))
tcp LISTEN 0 4096 127.0.0.1:631 0.0.0.0:* users:(("cupsd",pid=1206,fd=7))
tcp LISTEN 0 4096 [::1]:631 [::]:* users:(("cupsd",pid=1206,fd=6))
```

Terminal spacing has been condensed for readability. The original collected output is retained in the evidence file.

## 9. Host Baseline Analysis

| Attribute | Finding |
|---|---|
| Local Collection Time | 2026-12-07 22:39:19 WAT |
| Normalised UTC | 2026-12-07 21:39:19 UTC |
| System Uptime | 11 minutes |
| Logged-in Users | 1 |
| Established TCP Connections | 0 |
| TCP Listening Sockets | 4 |
| Unconnected UDP Sockets | 6 |
| Total Observed Listening/Unconnected Sockets | 10 |
| Associated Service Processes | 4 |

No established TCP connection was observed at the initial collection checkpoint.

However, this does not establish that the system had never communicated externally or that no UDP communication had occurred.

A live socket listing represents the state of the system at the time of collection.

## 10. Service Identification

| Process | PID | Protocol | Port | Observed Sockets |
|---|---:|---|---:|---:|
| systemd-resolved | 376 | TCP/UDP | 53 | 4 |
| chronyd | 935 | UDP | 323 | 2 |
| avahi-daemon | 778 | UDP | 5353 | 2 |
| cupsd | 1206 | TCP | 631 | 2 |

### Service Functions

**systemd-resolved:** Provides local DNS resolution services.

**chronyd:** Maintains system time synchronisation. UDP port 323 is associated with Chrony monitoring and control rather than the standard NTP service port.

**avahi-daemon:** Supports multicast DNS and local network service discovery.

**cupsd:** Provides printing-related services.

These processes were consistent with commonly encountered Ubuntu system services. Their names alone were not treated as proof of executable authenticity.

## 11. Network Exposure Assessment

The socket bindings revealed two categories of network exposure.

### Loopback-Bound Sockets

Eight sockets were bound to loopback addresses, including:

```text
127.0.0.1
127.0.0.53
127.0.0.54
::1
```

These bindings generally restrict direct access to the local host within the applicable network namespace.

### Wildcard-Bound Sockets

Avahi exposed two UDP sockets using:

```text
0.0.0.0:5353
[::]:5353
```

Wildcard binding permits communication through applicable interfaces, subject to multicast configuration, firewall rules and network restrictions.

Wildcard binding does not independently establish internet exposure.

No SSH listening socket on TCP port 22 was observed.

## 12. Understanding the ss Command

The following options were used throughout the investigation:

| Option | Meaning |
|---|---|
| -t | Display TCP sockets |
| -u | Display UDP sockets |
| -l | Display listening or applicable unconnected sockets |
| -n | Display numerical addresses and ports |
| -p | Display associated process information |
| -e | Display extended socket information |
| state established | Filter established TCP connections |

The extended information provided by `-e` was particularly useful because it exposed the socket inode needed for host-network correlation.

## 13. Generating Controlled Network Activity

A controlled HTTPS request was initiated using curl.

```bash
curl -4 --http1.1 --noproxy '*' --limit-rate 5 \
--max-time 120 -o /dev/null https://example.com/
```

### Command Explanation

| Argument | Function |
|---|---|
| -4 | Restrict communication to IPv4 |
| --http1.1 | Request HTTP/1.1 |
| --noproxy '*' | Bypass configured proxies |
| --limit-rate 5 | Limit transfer speed to approximately 5 bytes per second |
| --max-time 120 | Restrict total execution time to 120 seconds |
| -o /dev/null | Discard downloaded response content |

The transfer speed was deliberately restricted to increase the opportunity for live process inspection.

## 14. Initial Network Socket Investigation

### Command Executed

```bash
sudo ss -tnpe state established
```

### Actual Output

```text
Recv-Q Send-Q Local Address:Port Peer Address:Port Process

0 0 10.0.2.15:56584 104.20.23.154:443
users:(("curl",pid=6836,fd=5))
timer:(keepalive,54sec,0)
uid:1000 ino:42492 sk:b
cgroup:/user.slice/user-1000.slice/user@1000.service/app.slice/ptyxis-spawn-f17cff2f-e1bc-4272-9401-0982cd1b98a8.scope <->
```

Output spacing and line wrapping have been adjusted for readability.

### Initial Findings

| Attribute | Value |
|---|---|
| Local IP | 10.0.2.15 |
| Local Port | 56584 |
| Remote IP | 104.20.23.154 |
| Remote Port | 443 |
| Process Name | curl |
| PID | 6836 |
| File Descriptor | 5 |
| Socket Inode | 42492 |
| UID | 1000 |
| Receive Queue | 0 |
| Send Queue | 0 |

The output established an association between PID 6836 and an established TCP connection.

## 15. Initial Process Identification Attempt

The newest curl process was identified using:

```bash
PID=$(pgrep -n -x curl)

echo "Process ID: $PID"

ps -p "$PID" -o pid,ppid,user,lstart,etime,comm,args
```

### Actual Output

```text
Process ID: 9037

PID  PPID USER   STARTED                  ELAPSED COMMAND COMMAND
9037 5394 dansom Mon Dec 7 22:50:33 2026   00:36   curl    curl -4 --http1.1 --noproxy * --limit-rate 5 --max-time 120 -o /dev/null https://e
```

The original process command-line output was truncated by the terminal width.

### Investigative Discrepancy

| Evidence Source | PID |
|---|---:|
| ss | 6836 |
| pgrep and ps | 9037 |

Although both processes were named curl, they represented different process instances.

The socket inode associated with PID 6836 could not be attributed to PID 9037 without additional corroborating evidence.

This was an important investigative finding rather than merely a command execution problem.

## 16. Encountering Volatile Evidence

The following commands were executed:

```bash
sudo readlink /proc/"$PID"/exe

sudo ls -l /proc/"$PID"/fd/
```

### Actual Result

```text
ls: cannot access '/proc/9037/fd/': No such file or directory
```

No executable path was returned by the `readlink` command.

The most likely explanation was that the curl process terminated before the process information could be collected.

The exact cause of termination was not established.

### Security Relevance

Live process information is volatile. A process may terminate, change its open resources or be replaced before an investigator completes evidence collection.

This introduces timing-related inconsistencies between observations and subsequent investigative actions.

The issue is related to the broader Time-of-Check to Time-of-Use (TOCTOU) concept.

## 17. Understanding pgrep and Background Process Identification

The initial approach used:

```bash
PID=$(pgrep -n -x curl)
```

| Component | Meaning |
|---|---|
| pgrep | Search for matching running processes |
| -n | Select the newest matching process |
| -x | Require an exact process-name match |
| $(...) | Capture command output |
| PID | Store the selected process identifier |

The limitation is that the newest matching process is not necessarily the particular process associated with previously collected network evidence.

The corrective approach used:

```bash
PID=$!
```

In Bash, `$!` identifies the most recently launched asynchronous background job.

By capturing this value immediately after launching the controlled curl command, I could consistently investigate the intended process instance.

## 18. Automated Evidence Collection

To reduce the time between network and host evidence collection, the investigation was consolidated into a single Bash command block.

### Command Executed

```bash
sudo -v

curl -4 --http1.1 --noproxy '*' --limit-rate 5 \
--max-time 120 -o /dev/null https://example.com/ \
2>curl-transfer.log &

PID=$!

sleep 3

{
    echo "===== COLLECTION TIME ====="
    date -Is

    echo "===== PROCESS ID ====="
    echo "$PID"

    echo "===== NETWORK SOCKET ====="
    sudo ss -tnpe state established | grep "pid=$PID,"

    echo "===== PROCESS DETAILS ====="
    ps -ww -p "$PID" -o pid,ppid,user,lstart,etime,comm,args

    echo "===== EXECUTABLE ====="
    sudo readlink /proc/"$PID"/exe

    echo "===== FILE DESCRIPTORS ====="
    sudo ls -l /proc/"$PID"/fd/

    echo "===== PROCESS ANCESTRY ====="
    pstree -sp "$PID"

} 2>&1 | tee process-socket-evidence.txt
```

## 19. Bash Automation Concepts

| Syntax | Function |
|---|---|
| sudo -v | Refresh or validate sudo credentials |
| & | Execute a command asynchronously |
| $! | Obtain the background job PID |
| sleep 3 | Introduce a three-second delay |
| 2> | Redirect standard error |
| 2>&1 | Merge standard error into standard output |
| tee | Display and save command output |
| { ... } | Group multiple commands |
| ps -ww | Avoid ordinary process output-width truncation |
| grep | Filter output for the intended process |

The automated collection reduced manual delays and ensured that the same PID was used across multiple investigative commands.

However, it did not make the collection atomic or completely eliminate evidence volatility.

## 20. Successful Automated Collection

### Actual Output

```text
[1] 9101

===== COLLECTION TIME =====
2026-12-07T22:56:57+01:00

===== PROCESS ID =====
9101

===== NETWORK SOCKET =====
0 0 10.0.2.15:55854 104.20.23.154:443
users:(("curl",pid=9101,fd=5))
timer:(keepalive,57sec,0)
uid:1000 ino:48881 sk:c
cgroup:/user.slice/user-1000.slice/user@1000.service/app.slice/vte-spawn-8b37288e-5dfe-4bcb-88a6-a36cfed0d589.scope <->

===== PROCESS DETAILS =====
PID  PPID USER   STARTED                  ELAPSED COMMAND COMMAND
9101 5188 dansom Mon Dec 7 22:56:53 2026   00:03   curl    curl -4 --http1.1 --noproxy * --limit-rate 5 --max-time 120 -o /dev/null https://example.com/

===== EXECUTABLE =====
/usr/bin/curl

===== FILE DESCRIPTORS =====
total 0
lrwx------  1 dansom dansom 64 Dec 7 22:56 0 -> /dev/pts/0
lrwx------  1 dansom dansom 64 Dec 7 22:56 1 -> /dev/pts/0
l-wx------  1 dansom dansom 64 Dec 7 22:56 2 -> /home/dansom/security-labs/day19-host-network-correlation/curl-transfer.log
lrwx------  1 dansom dansom 64 Dec 7 22:56 3 -> anon_inode:[eventfd]
lrwx------  1 dansom dansom 64 Dec 7 22:56 4 -> anon_inode:[eventfd]
lrwx------+ 1 dansom dansom 64 Dec 7 22:56 5 -> socket:[48881]
l-wx------  1 dansom dansom 64 Dec 7 22:56 6 -> /dev/null

===== PROCESS ANCESTRY =====
systemd(1)---systemd(1469)---gnome-shell(1893)---terminator(5136)---bash(5188)---curl(9101)
```

Output spacing and wrapping have been adjusted for readability.

## 21. Successful Process Investigation

| Attribute | Observed Value |
|---|---|
| Process Name | curl |
| PID | 9101 |
| PPID | 5188 |
| Process Owner | dansom |
| UID | 1000 |
| Executable | /usr/bin/curl |
| Process Start Time | 22:56:53 WAT |
| Collection Time | 22:56:57 WAT |
| Reported Elapsed Time | 00:03 |
| Local IP | 10.0.2.15 |
| Local Port | 55854 |
| Remote IP | 104.20.23.154 |
| Remote Port | 443 |
| Socket Inode | 48881 |
| Network File Descriptor | 5 |
| Connection State | ESTABLISHED |

The process start time and collection time were consistent with the controlled background execution.

## 22. Understanding the Linux /proc Filesystem

The `/proc` filesystem provides an interface to information maintained by the Linux kernel.

Relevant process-specific entries include:

| Entry | Investigative Purpose |
|---|---|
| /proc/PID/exe | Identify the associated executable |
| /proc/PID/cmdline | Examine process arguments |
| /proc/PID/status | Examine process status and identifiers |
| /proc/PID/cwd | Identify the working directory |
| /proc/PID/fd/ | Examine open file descriptors |
| /proc/PID/fdinfo/ | Examine additional descriptor information |
| /proc/PID/maps | Examine memory mappings |
| /proc/PID/environ | Examine process environment information |

Only the executable link and file descriptor directory were directly examined through `/proc` during this practical.

Environment variables were not collected because they may contain sensitive information such as credentials and API keys.

## 23. Executable Identification

The following command was used:

```bash
sudo readlink /proc/"$PID"/exe
```

### Actual Result

```text
/usr/bin/curl
```

This identified the executable associated with the running process.

However, an expected executable path does not independently establish that the binary is authentic, unmodified or free from malicious behaviour.

Executable integrity verification would require additional investigation.

## 24. File Descriptor Investigation

The following command was used:

```bash
sudo ls -l /proc/"$PID"/fd/
```

Seven file descriptors were observed.

| FD | Resource | Interpretation |
|---:|---|---|
| 0 | /dev/pts/0 | Standard input |
| 1 | /dev/pts/0 | Standard output |
| 2 | curl-transfer.log | Redirected standard error |
| 3 | anon_inode:[eventfd] | Kernel event notification |
| 4 | anon_inode:[eventfd] | Kernel event notification |
| 5 | socket:[48881] | Network socket |
| 6 | /dev/null | Discarded response content |

File descriptors are process-local identifiers.

Different processes can use the same descriptor number for completely different resources.

Consequently, a descriptor number must be interpreted alongside the associated process and collection context.

## 25. Standard Error Redirection

The curl command included:

```bash
2>curl-transfer.log
```

This redirected standard error to a laboratory file.

The corresponding evidence was observed in:

```text
2 -> /home/dansom/security-labs/day19-host-network-correlation/curl-transfer.log
```

Curl commonly writes transfer progress and error information to standard error.

This demonstrates the relationship between Bash redirection and the file descriptors maintained by the operating system.

## 26. Understanding /dev/null

The curl command also included:

```bash
-o /dev/null
```

The corresponding file descriptor was:

```text
6 -> /dev/null
```

The `/dev/null` device discards data written to it.

This allowed the controlled network request to be generated without retaining the downloaded response body.

## 27. Understanding eventfd

Two additional descriptors were observed:

```text
3 -> anon_inode:[eventfd]
4 -> anon_inode:[eventfd]
```

An eventfd is a Linux kernel mechanism that supports event notification and coordination between application components.

These descriptors are commonly encountered in event-driven applications.

Their presence alone is not an indicator of malicious activity.

The precise internal function of these two eventfd objects was not investigated during this laboratory.

## 28. Socket Inode Correlation

The primary objective of the investigation was achieved by correlating network evidence with process-level evidence.

### Network Evidence

```text
users:(("curl",pid=9101,fd=5))
uid:1000 ino:48881
```

### Process Evidence

```text
5 -> socket:[48881]
```

### Correlation Matrix

| Identifier | Network Evidence | Process Evidence | Result |
|---|---|---|---|
| PID | 9101 | 9101 | MATCH |
| File Descriptor | 5 | 5 | MATCH |
| Socket Inode | 48881 | 48881 | MATCH |
| User Context | UID 1000 | dansom | CONSISTENT |

### Relationship Diagram

```text
Process: curl
Executable: /usr/bin/curl
PID: 9101
User: dansom
        |
        v
/proc/9101/fd/5
        |
        v
Kernel Socket
Inode: 48881
        |
        v
10.0.2.15:55854
        |
        v
104.20.23.154:443
```

The matching identifiers corroborate the relationship between the observed process and the network socket within the collection window.

Both views ultimately depend on kernel-maintained information, so this is complementary host-network evidence rather than completely independent evidence sources.

## 29. Process Ancestry Investigation

### Command Executed

```bash
pstree -sp "$PID"
```

### Actual Output

```text
systemd(1)---systemd(1469)---gnome-shell(1893)---terminator(5136)---bash(5188)---curl(9101)
```

### Reconstructed Process Tree

```text
systemd (PID 1)
└── systemd (PID 1469)
    └── gnome-shell (PID 1893)
        └── terminator (PID 5136)
            └── bash (PID 5188)
                └── curl (PID 9101)
```

| Process | PID | Role |
|---|---:|---|
| systemd | 1 | System initialisation |
| systemd | 1469 | User-level service management context |
| gnome-shell | 1893 | Graphical desktop environment |
| terminator | 5136 | Terminal emulator |
| bash | 5188 | Command-line shell |
| curl | 9101 | Controlled network request |

The process ancestry was consistent with interactive execution through a graphical terminal and Bash.

The parent PID obtained from `ps` also matched the Bash process identified through `pstree`.

## 30. Security Significance of Process Ancestry

Process ancestry helps establish the execution context of an application.

For example:

```text
Terminal → Bash → curl
```

May be consistent with interactive user activity.

```text
Cron → Script → curl
```

May be consistent with scheduled automation.

```text
Web Server → Shell → curl
```

May warrant additional investigation depending on the application's expected behaviour.

These examples demonstrate why an investigator should examine the context of an application rather than classify activity solely by its process name.

Process ancestry is an investigative indicator, not conclusive proof of intent.

## 31. Investigation Timeline

| Event | WAT | UTC |
|---|---|---|
| Initial host-network baseline | 22:39:19 | 21:39:19 |
| Second curl instance started, PID 9037 | 22:50:33 | 21:50:33 |
| Corrective curl instance started, PID 9101 | 22:56:53 | 21:56:53 |
| Successful automated evidence collection | 22:56:57 | 21:56:57 |

All timestamps relate to 7 December 2026.

The exact collection times for the first socket observation, the failed `/proc` inspection and the final hash verification were not recorded in the submitted terminal output.

## 32. Digital Evidence Register

| Evidence ID | Filename | Description |
|---|---|---|
| SOC-006-E001 | host-network-baseline.txt | Initial host and network state |
| SOC-006-E002 | process-socket-evidence.txt | Correlated process, socket and ancestry information |
| SOC-006-E003 | curl-transfer.log | Curl standard error and transfer information |
| SOC-006-E004 | SHA256SUMS.txt | Evidence integrity manifest |

The evidence identifiers were assigned for laboratory documentation and organisation.

## 33. Evidence Integrity Preservation

SHA-256 fingerprints were generated for the three collected evidence files.

### Command Executed

```bash
sha256sum host-network-baseline.txt \
process-socket-evidence.txt \
curl-transfer.log > SHA256SUMS.txt
```

This created a manifest containing the cryptographic fingerprints of the evidence files.

## 34. Evidence Integrity Verification

### Command Executed

```bash
sha256sum -c SHA256SUMS.txt
```

### Actual Output

```text
host-network-baseline.txt: OK
process-socket-evidence.txt: OK
curl-transfer.log: OK
```

### Verification Results

| Evidence | Result |
|---|---|
| Host-network baseline | PASS |
| Process-socket evidence | PASS |
| Curl transfer log | PASS |
| Overall Verification Rate | 100% |

All three evidence files matched their recorded SHA-256 fingerprints at the verification checkpoint.

## 35. Recorded SHA-256 Fingerprints

### Command Executed

```bash
cat SHA256SUMS.txt
```

### Actual Output

```text
50ba359a4e966b528379388c43e447520ae3a38012ca2b7c29d48c9ad67c2bd3  host-network-baseline.txt
9a979d74883f57dc1408b32eda8b77a0620cdf4f5d5e00313e9c4c6970c19d60  process-socket-evidence.txt
a378725d439008f0597b2813be9c4ee6c026d343fc31edabcb18ea0257258719  curl-transfer.log
```

These fingerprints provide a reference for future evidence integrity verification.

Matching hashes establish consistency with the recorded reference at the time of verification. They do not independently prove that the evidence was authentic when collected or that it remained continuously unchanged between verification checkpoints.

## 36. Investigation Findings

| Finding | Assessment |
|---|---|
| Initial established TCP connections | 0 observed |
| Initial listening/unconnected sockets | 10 |
| Initial process correlation attempt | Inconsistent PIDs |
| Volatile evidence encountered | Yes |
| Corrective automated collection | Successful |
| Controlled process identified | curl |
| Process PID | 9101 |
| Socket inode | 48881 |
| Matching file descriptor | 5 |
| Process ancestry reconstructed | Yes |
| Executable path identified | Yes |
| Evidence files verified | 3 of 3 |
| Confirmed malicious activity | None identified within the investigated scope |

## 37. Incident Classification

| Assessment Category | Result |
|---|---|
| Activity Classification | Benign |
| Confidence | High |
| Incident Severity | Informational |
| Confirmed Compromise | No evidence identified |
| Immediate Containment Required | No |

The classification applies specifically to the controlled curl activity observed during the laboratory.

The assessment is supported by:

- Deliberate initiation of the network request.
- Consistent command-line arguments.
- Matching process identifiers.
- Matching socket inode and file descriptor.
- Expected user context.
- Consistent process ancestry.
- Expected executable path.

The observed outbound TCP connection was classified as benign with high confidence.

This conclusion does not establish that the entire operating system or curl executable was independently verified as uncompromised.

## 38. Investigative Reasoning and Knowledge Retention

### Question 1: Why is socket inode correlation stronger than process-name matching?

Matching process names does not establish that two observations refer to the same process instance.

Matching the PID, file descriptor and socket inode provides stronger corroboration because the observations identify the same process-associated socket within the collection window.

### Question 2: Why did pgrep introduce an investigative inconsistency?

The command selected the newest matching curl process rather than the particular process identified during the earlier network investigation.

Capturing `$!` immediately after background execution allowed the intended process to be identified consistently.

### Question 3: Is the executable path sufficient to establish legitimacy?

No. An expected executable path does not independently establish binary authenticity or benign behaviour.

Additional evidence, including execution context, package verification, executable integrity and behavioural information, may be required.

### Question 4: Does TCP port 443 conclusively establish HTTPS communication?

No. Port 443 is commonly associated with HTTPS, but applications can communicate using other protocols over that port.

In this laboratory, the command-line arguments indicated an intended HTTPS request. The application protocol and TLS session were not independently inspected.

### Question 5: Why is process ancestry relevant?

Process ancestry helps identify the execution context of a process and provides information about its parent and upstream processes.

This can help distinguish interactive execution from automated or potentially suspicious activity.

## 39. Investigation Limitations

The following limitations were identified:

- The first socket observation and subsequent process inspection referred to different PIDs.
- Live process evidence disappeared during the initial manual investigation.
- The exact reason for the initial process termination was not established.
- The automated collection was sequential rather than atomic.
- The fixed three-second delay may not be sufficient under different network conditions.
- Process IDs and file descriptors can be reused.
- Executable authenticity was not independently verified.
- No packet capture was collected during this laboratory.
- TLS negotiation and application-layer content were not independently inspected.
- The final curl exit status was not recorded in the submitted results.
- The contents of curl-transfer.log were not independently reviewed during the assessment.
- Process termination before hashing was not explicitly documented.
- File sizes and detailed filesystem metadata were not submitted.
- The integrity manifest was not digitally signed.
- Evidence hashes establish integrity relative to the recorded manifest at verification checkpoints, not continuous integrity.

These limitations do not invalidate the successful socket correlation but define the scope and strength of the conclusions.

## 40. Recommended Future Improvements

Future versions of the evidence collection workflow could include:

- Automated process existence checks.
- Connection readiness checks instead of a fixed delay.
- Explicit collection of command exit statuses.
- UTC timestamps for each investigative command.
- Process start-time validation to reduce PID reuse risks.
- Automated socket inode extraction and comparison.
- Package ownership and executable integrity verification.
- Structured JSON evidence output.
- Error handling and unique evidence filenames.
- Digital signatures for evidence manifests.
- Integration with endpoint monitoring and SIEM platforms.

These improvements are proposed future work and were not implemented during this laboratory.

## 41. Relevance to SOC Analysis and Digital Investigations

This laboratory demonstrates competencies relevant to:

| Professional Area | Application |
|---|---|
| SOC Analysis | Investigating suspicious network alerts |
| Digital Forensics | Collecting and preserving volatile evidence |
| Incident Response | Identifying processes associated with network activity |
| Threat Hunting | Examining unusual process and network relationships |
| Endpoint Security | Investigating executable and process behaviour |
| Linux Administration | Understanding system processes and resources |
| Security Automation | Reducing manual evidence collection delays |
| DevSecOps | Developing repeatable security investigation workflows |

The ability to correlate network and endpoint information is particularly important when investigating potential command-and-control communication, unauthorised applications, compromised services and suspicious outbound activity.

No such malicious activity was demonstrated or confirmed in this laboratory.

## 42. Laboratory Assessment

| Assessment Component | Score | Maximum | Percentage |
|---|---:|---:|---:|
| Active Recall | 35 | 40 | 87.50% |
| Host-Network Baseline | 20 | 20 | 100% |
| Live Process Investigation | 50 | 50 | 100% |
| Investigative Reasoning | 27 | 30 | 90% |
| Evidence Integrity | 20 | 20 | 100% |
| **Total** | **152** | **160** | **95%** |

### Practical Proficiency

90/90 — 100%

### Theoretical and Investigative Reasoning

62/70 — 88.57%

These results represent a guided laboratory assessment rather than an independent professional certification examination.

## 43. Personal Reflection

One of the most important lessons from this laboratory was understanding that live digital investigations require more than knowledge of individual Linux commands.

During my initial investigation, I identified a curl process through its network connection. However, when I attempted to investigate the process using pgrep, I obtained a different process identifier.

I also encountered a situation where the process terminated before I could examine its file descriptors.

This experience helped me understand the volatility of live evidence and the importance of maintaining consistency throughout an investigation.

By using Bash automation and capturing the background process identifier with `$!`, I was able to collect network information, process details, executable information, file descriptors and process ancestry using the same PID.

The most significant achievement was successfully matching socket inode 48881 from the network investigation with the socket inode referenced by file descriptor 5 in the process investigation.

I also learned that an executable name, expected file path or familiar destination port is not sufficient on its own to establish legitimacy.

This laboratory strengthened my understanding of the relationship between networking, operating systems, digital investigations and security automation.

## 44. Repository Structure

```text
case-006-host-network-correlation/
├── README.md
└── evidence/
    ├── host-network-baseline.txt
    ├── process-socket-evidence.txt
    ├── curl-transfer.log
    └── SHA256SUMS.txt
```

## 45. Reproducing the Investigation

The commands documented in this laboratory can be reproduced within an authorised Linux environment containing Bash, curl, iproute2, procps, psmisc and GNU coreutils.

Process identifiers, file descriptors, socket inodes, timestamps, network addresses and process ancestry will vary between systems and execution instances.

To verify the preserved evidence after downloading or cloning the repository:

```bash
cd soc-analysis/case-006-host-network-correlation/evidence

sha256sum -c SHA256SUMS.txt
```

Expected result for unchanged evidence:

```text
host-network-baseline.txt: OK
process-socket-evidence.txt: OK
curl-transfer.log: OK
```

## 46. References and Further Reading

- [Linux Kernel Documentation — The /proc Filesystem](https://docs.kernel.org/6.13/filesystems/proc.html)
- [Linux Programmer's Manual — proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html)
- [Linux Manual — ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html)
- [Linux Manual — ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html)
- [GNU Bash Manual](https://www.gnu.org/software/bash/manual/)
- [curl Command-Line Documentation](https://curl.se/docs/manpage.html)
- [GNU Coreutils — SHA-2 Utilities](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html)

## 47. Conclusion

The SOC-006 laboratory successfully demonstrated the correlation of live network activity with Linux host-level evidence.

Through the investigation, a controlled TCP connection was associated with a specific process, executable, user account, file descriptor and kernel socket inode.

An initial evidence collection inconsistency was identified and resolved through Bash-assisted automation.

Three evidence files were preserved and successfully verified using SHA-256 fingerprints.

The investigated activity was classified as benign with high confidence based on the available evidence and known laboratory context.

This project represents another practical milestone in my Cybersecurity and DevSecOps mastery programme, with particular emphasis on SOC analysis, digital investigations, Linux, networking and security automation.

---

**Author:** Femi Daniel Somuyiwa

**Learning Track:** Cybersecurity & DevSecOps Mastery

**Focus Areas:** SOC Analysis | Digital Investigations | Linux | Networking | Security Automation | Cloud Security

**Laboratory Status:** Completed

**Final Assessment:** 95%
