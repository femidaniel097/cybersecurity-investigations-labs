# DFIR-001 — Linux File Metadata Analysis and Digital Evidence Integrity

## 1. Project Overview

This laboratory investigation forms part of my ongoing Cybersecurity & DevSecOps mastery programme, with particular emphasis on Digital Forensics and Incident Response (DFIR), digital investigations, Linux security and evidence handling.

The objective was to investigate how Linux filesystem metadata responds to different file operations and demonstrate how cryptographic hashing can be used to verify digital evidence integrity.

Using a controlled laboratory environment, I created a synthetic investigation report, acquired its metadata, established a SHA-256 baseline, created an independent working copy, modified its permissions and subsequently altered its contents.

The investigation demonstrated that filesystem metadata can change without affecting a file's cryptographic hash, while content modification can be detected through checksum verification.

---

## 2. Laboratory Information

| Attribute | Description |
|---|---|
| Laboratory ID | DFIR-001 |
| Learning Day | Day 17 |
| Date | 5 December 2026 |
| Category | Digital Forensics and Incident Response |
| Operating System | Ubuntu Linux |
| Virtualisation | Oracle VirtualBox |
| Hostname | dansom-VirtualBox |
| Laboratory Type | Controlled forensic simulation |
| Timezone | WAT (UTC+1) |
| Investigation Status | Completed |
| Assessment Score | 97.69% |
| Evidence Classification | Synthetic laboratory evidence |

---

## 3. Investigation Objectives

- Understand Linux filesystem metadata.
- Examine file ownership, permissions and inode numbers.
- Interpret access, modification, change and birth timestamps.
- Establish a digital evidence integrity baseline.
- Create an independent forensic working copy.
- Investigate the effect of permission changes on file metadata.
- Investigate the effect of content modification on file integrity.
- Verify digital evidence using SHA-256 checksum manifests.
- Understand the limitations of filesystem timestamps and cryptographic hashes.
- Understand the principles of digital signatures and public key trust.
- Develop evidence-based investigative reasoning.

---

## 4. Investigation Scenario

A simulated confidential investigation report was created on a Linux workstation.

The investigation sought to establish:

1. The original attributes of the report.
2. Whether an independent copy could retain identical file contents.
3. Whether changing file permissions would affect its SHA-256 fingerprint.
4. Whether content modification could be detected through cryptographic verification.
5. Whether filesystem timestamps could independently establish the history of a file.
6. How digital signatures could address the limitations of ordinary hashing.

All activities were performed on synthetic evidence within my authorised laboratory environment.

No real confidential investigation records or production systems were involved.

---

## 5. Tools and Commands Used

| Tool | Purpose |
|---|---|
| `mkdir` | Create laboratory directories |
| `cd` | Navigate the filesystem |
| `date` | Record system time and timezone |
| `echo` | Generate and append synthetic evidence |
| `ls -li` | Examine file attributes and inode numbers |
| `stat` | Acquire detailed filesystem metadata |
| `file` | Identify file content type |
| `sha256sum` | Calculate and verify cryptographic hashes |
| `cp -p` | Create a working copy while preserving selected attributes |
| `chmod` | Modify file permissions |
| `>` | Redirect output into a file |
| `>>` | Append output to an existing file |

---

## 6. Investigation Methodology

The investigation followed the workflow below:

```text
Create synthetic evidence
          |
          v
Acquire original file metadata
          |
          v
Calculate SHA-256 baseline
          |
          v
Create independent working copy
          |
          v
Compare original and working copy
          |
          v
Modify working copy permissions
          |
          v
Verify content integrity
          |
          v
Establish checksum manifest
          |
          v
Modify working copy contents
          |
          v
Verify original and modified files
          |
          v
Analyse and document findings
```

The original evidence file was retained throughout the experiment. Intentional permission and content modifications were performed on the working copy.

---

## 7. Stage One — Laboratory Environment Preparation

### Commands

```bash
mkdir -p ~/security-labs/day17-digital-forensics

cd ~/security-labs/day17-digital-forensics

date -Is
```

### Observed Output

```text
2026-12-05T21:43:48+01:00
```

### Working Directory

```text
/home/dansom/security-labs/day17-digital-forensics
```

### Analysis

Recording the system time and timezone provides temporal context for subsequent investigative activities.

Timezone awareness is particularly important when correlating evidence collected from multiple systems.

However, the recorded system time was not independently validated against a trusted external time source.

---

## 8. Stage Two — Synthetic Evidence Creation

### Command

```bash
echo "Confidential investigation report. Case ID: DFIR-001." > investigation.txt
```

### Evidence Information

| Attribute | Value |
|---|---|
| Evidence ID | DFIR-001-E001 |
| Filename | investigation.txt |
| Evidence Type | Text document |
| Source | Controlled laboratory creation |
| Classification | Synthetic evidence |

### File Contents

```text
Confidential investigation report. Case ID: DFIR-001.
```

The file was designated as the original evidence for the experiment.

---

## 9. Stage Three — Initial File Attribute Examination

### Command

```bash
ls -li investigation.txt
```

### Observed Output

```text
1313661 -rw-rw-r-- 1 dansom dansom 54 Dec  5 21:43 investigation.txt
```

### Interpretation

| Attribute | Observed Value |
|---|---|
| Inode number | 1313661 |
| File type | Regular file |
| Permissions | 0664 |
| Hard link count | 1 |
| Owner | dansom |
| Group | dansom |
| Logical file size | 54 bytes |
| Filename | investigation.txt |

The inode number identifies the filesystem object within its filesystem.

The filename is associated with the inode through a directory entry.

The hard link count of one indicates that one directory entry referenced the inode at the time of examination.

---

## 10. Stage Four — Detailed Metadata Acquisition

### Command

```bash
stat investigation.txt
```

### Observed Output

```text
  File: investigation.txt
  Size: 54
  Blocks: 8
  IO Block: 4096
  regular file
Device: 8,2
Inode: 1313661
Links: 1
Access: (0664/-rw-rw-r--)
Uid: (1000/dansom)
Gid: (1000/dansom)

Access: 2026-12-05 21:43:48.936030863 +0100
Modify: 2026-12-05 21:43:48.691032627 +0100
Change: 2026-12-05 21:43:48.691032627 +0100
 Birth: 2026-12-05 21:43:48.691032627 +0100
```

The output above retains the observed values with spacing adjusted for readability.

---

## 11. Understanding Linux File Metadata

Metadata is information describing a file rather than necessarily forming part of its contents.

Examples include:

- File size.
- File ownership.
- Group ownership.
- Access permissions.
- Inode number.
- Hard link count.
- Filesystem timestamps.
- Allocated storage blocks.
- Filesystem device identifier.

In digital investigations, metadata provides valuable contextual information about files and their observed state.

However, metadata alone cannot conclusively establish the identity, intention or actions of an individual.

---

## 12. Linux Filesystem Timestamps

| Timestamp | Description |
|---|---|
| `atime` | Last recorded access to file contents |
| `mtime` | Last modification of file contents |
| `ctime` | Last change to inode status |
| `btime` | File creation or birth time, where supported |

### Important Distinction

`ctime` means change time, not creation time.

A permission or ownership modification can update `ctime` without modifying the file contents.

### Original Evidence Timestamps

| Timestamp | Observed Time |
|---|---|
| Birth | 21:43:48.691032627 |
| Modify | 21:43:48.691032627 |
| Change | 21:43:48.691032627 |
| Access | 21:43:48.936030863 |

All timestamps were recorded on 5 December 2026 in WAT.

### Analysis

The birth, modification and change timestamps were identical.

This was consistent with a newly created file whose contents were written during creation.

The access timestamp was approximately 245 milliseconds later.

The specific process responsible for the recorded access could not be established from the metadata alone.

---

## 13. Logical File Size Versus Allocated Storage

The original evidence reported:

```text
Size: 54
Blocks: 8
IO Block: 4096
```

The file contained 54 bytes of logical data.

The reported allocated blocks represented:

```text
8 × 512 bytes = 4096 bytes
```

Therefore:

| Measurement | Value |
|---|---|
| Logical file size | 54 bytes |
| Reported allocated storage | 4096 bytes |
| Preferred I/O block size | 4096 bytes |

This demonstrates that the logical size of a file may differ from its allocated storage.

The `IO Block` field represents the preferred block size for filesystem I/O and should not automatically be interpreted as the allocation unit of every filesystem.

---

## 14. Stage Five — File Type Identification

### Command

```bash
file investigation.txt
```

### Observed Output

```text
investigation.txt: ASCII text
```

### Analysis

The file was identified as ASCII text.

The `file` command examines characteristics of file contents to determine the apparent file type rather than relying exclusively on the filename extension.

This is useful in digital investigations because file extensions can be misleading.

File type identification is not necessarily proof that a file is safe or that its contents are authentic.

---

## 15. Stage Six — SHA-256 Evidence Baseline

### Command

```bash
sha256sum investigation.txt
```

### Observed Output

```text
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  investigation.txt
```

### Evidence Integrity Register

| Attribute | Value |
|---|---|
| Evidence ID | DFIR-001-E001 |
| Filename | investigation.txt |
| Algorithm | SHA-256 |
| Digest length | 256 bits |
| Hexadecimal length | 64 characters |
| Baseline status | Established |

### Recorded SHA-256 Fingerprint

```text
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb
```

### Security Relevance

SHA-256 produces a fixed-length digest derived from file contents.

It can be used to detect differences between a file and a previously established integrity baseline.

A standard file-content hash does not include filesystem metadata such as:

- Ownership.
- Permissions.
- Inode number.
- Creation timestamp.
- Access timestamp.
- Modification timestamp.

A matching hash provides extremely high confidence that the file contents match the trusted reference.

It does not independently establish authenticity, truthfulness or uninterrupted preservation.

---

## 16. Stage Seven — Independent Working Copy

### Laboratory Command

```bash
cp -p investigation.txt working-copy.txt
```

The `-p` option attempts to retain the source file's permissions, ownership, access time and modification time when supported and permitted.

A newly created independent copy has its own inode and filesystem history.

The separate output immediately following the copy operation was not retained in the submitted laboratory transcript. The subsequent metadata and matching hashes were consistent with the intended copy operation.

### Working Copy Identification

| Attribute | Value |
|---|---|
| Evidence ID | DFIR-001-E002 |
| Filename | working-copy.txt |
| Purpose | Controlled forensic experimentation |
| Source | investigation.txt |

### Copying Versus Hard Linking

```text
Independent copies:

investigation.txt --> Inode 1313661
working-copy.txt  --> Inode 1313667
```

The two files are independent filesystem objects.

By contrast, hard links reference the same inode:

```text
Hypothetical hard link example:

report.txt      ----+
                    +--> Same inode
report-link.txt ----+
```

Modifying file contents through either hard link affects the contents accessible through both filenames.

Therefore, a hard link is not an appropriate substitute for an independent forensic working copy.

---

## 17. Stage Eight — Controlled Permission Modification

### Command

```bash
chmod 600 working-copy.txt
```

### Purpose

The objective was to determine whether modifying permissions would alter the file's contents or SHA-256 fingerprint.

### Permission Comparison

| Permission | Original Evidence | Working Copy |
|---|---|---|
| Octal mode | 0664 | 0600 |
| Owner | Read and write | Read and write |
| Group | Read and write | No access |
| Others | Read | No access |

The original permissions permitted group-level writing and read access for other users at the file level.

The working copy was restricted to owner-level reading and writing.

Actual accessibility also depends on directory permissions, privileges and other access controls.

---

## 18. Stage Nine — Metadata Examination After Permission Modification

### Commands

```bash
stat working-copy.txt

sha256sum investigation.txt working-copy.txt
```

### Observed Metadata

```text
  File: working-copy.txt
  Size: 54
  Blocks: 8
  IO Block: 4096
  regular file
Device: 8,2
Inode: 1313667
Links: 1
Access: (0600/-rw-------)
Uid: (1000/dansom)
Gid: (1000/dansom)

Access: 2026-12-05 22:07:22.584642551 +0100
Modify: 2026-12-05 21:43:48.691032627 +0100
Change: 2026-12-05 22:10:20.751319686 +0100
 Birth: 2026-12-05 22:07:22.362637968 +0100
```

### Observed SHA-256 Output

```text
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  investigation.txt

ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  working-copy.txt
```

### Result

Both files produced identical SHA-256 fingerprints despite having different inode numbers, permissions and filesystem timestamps.

This demonstrated that identical file contents can exist alongside different filesystem metadata.

---

## 19. Original Evidence and Working Copy Comparison

| Attribute | Original Evidence | Working Copy |
|---|---|---|
| Inode | 1313661 | 1313667 |
| File size | 54 bytes | 54 bytes |
| Allocated blocks | 8 | 8 |
| Device | 8,2 | 8,2 |
| Permissions | 0664 | 0600 |
| Owner | dansom | dansom |
| Group | dansom | dansom |
| Hard links | 1 | 1 |
| SHA-256 | Identical | Identical |

### Timestamp Comparison

| Timestamp | Original Baseline | Working Copy |
|---|---|---|
| Access | 21:43:48.936 | 22:07:22.584 |
| Modify | 21:43:48.691 | 21:43:48.691 |
| Change | 21:43:48.691 | 22:10:20.751 |
| Birth | 21:43:48.691 | 22:07:22.362 |

### Finding

The working copy retained the original content modification timestamp but had a different birth timestamp and inode number.

The observed change timestamp was consistent with the permission modification.

The immediate pre-`chmod` metadata snapshot was not retained, so the precise before-and-after change timestamp comparison could not be independently established from the submitted outputs.

---

## 20. Stage Ten — Investigation of Timestamp Discrepancies

An interesting observation was that the working copy's modification timestamp was older than its birth timestamp.

```text
Modification:
2026-12-05 21:43:48.691032627 +0100

Birth:
2026-12-05 22:07:22.362637968 +0100
```

The modification timestamp preceded the birth timestamp by approximately 23 minutes and 34 seconds.

### Explanation

A copying operation can create a new filesystem object while retaining the source file's historical modification timestamp.

Consequently, a modification timestamp older than the birth timestamp does not necessarily indicate malicious timestamp manipulation.

Other operations that may produce similar discrepancies include:

- Backup restoration.
- Archive extraction.
- File synchronisation.
- Cross-filesystem copying.
- File migration between computers.

### Investigative Relevance

An investigator should consider legitimate explanations before classifying unusual timestamps as malicious.

Potential corroborating sources include:

- Shell command history.
- System logs.
- Audit records.
- Backup records.
- File transfer logs.
- Metadata patterns across related files.

These corroborating sources were discussed but were not independently examined during this laboratory.

---

## 21. Stage Eleven — Checksum Manifest

### Laboratory Command

```bash
sha256sum investigation.txt working-copy.txt > SHA256SUMS.txt
```

### Verification Command

```bash
sha256sum -c SHA256SUMS.txt
```

The checksum manifest provides a reference against which subsequent file contents can be compared.

### Expected Initial Manifest Contents

```text
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  investigation.txt
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  working-copy.txt
```

These expected entries are derived from the observed matching hashes before content modification.

The initial manifest contents and initial verification output were not separately submitted. However, the subsequent checksum verification confirmed that a manifest was available and detected the intentional modification.

---

## 22. Stage Twelve — Controlled Content Modification

### Command

```bash
echo "Additional investigation findings." >> working-copy.txt
```

### Purpose

The objective was to determine whether modifying the contents of the working copy would:

- Change its logical file size.
- Change its inode number.
- Change its filesystem timestamps.
- Invalidate its original SHA-256 checksum.

The append operator `>>` was used to add information to the existing file rather than replace its contents.

Only the working copy was intentionally modified.

---

## 23. Stage Thirteen — Metadata Examination After Content Modification

### Command

```bash
stat working-copy.txt
```

### Observed Output

```text
  File: working-copy.txt
  Size: 89
  Blocks: 8
  IO Block: 4096
  regular file
Device: 8,2
Inode: 1313667
Links: 1
Access: (0600/-rw-------)
Uid: (1000/dansom)
Gid: (1000/dansom)

Access: 2026-12-05 22:20:10.632467102 +0100
Modify: 2026-12-05 22:20:10.122456609 +0100
Change: 2026-12-05 22:20:10.122456609 +0100
 Birth: 2026-12-05 22:07:22.362637968 +0100
```

---

## 24. Before-and-After Content Modification Analysis

| Attribute | Before Modification | After Modification | Result |
|---|---|---|---|
| File size | 54 bytes | 89 bytes | Changed |
| Allocated blocks | 8 | 8 | Unchanged |
| Inode | 1313667 | 1313667 | Unchanged |
| Permissions | 0600 | 0600 | Unchanged |
| Owner | dansom | dansom | Unchanged |
| Access time | 22:07:22.584 | 22:20:10.632 | Changed |
| Modify time | 21:43:48.691 | 22:20:10.122 | Changed |
| Change time | 22:10:20.751 | 22:20:10.122 | Changed |
| Birth time | 22:07:22.362 | 22:07:22.362 | Unchanged |

### File Size Calculation

The appended sentence contained 34 ASCII characters and one newline character.

```text
Original size:       54 bytes
Appended characters: 34 bytes
Newline:              1 byte
--------------------------------
Final size:          89 bytes
```

### Inode Analysis

The inode number remained unchanged because the append operation modified an existing filesystem object rather than creating a new one.

### Timestamp Analysis

The modification and change timestamps were updated.

The birth timestamp remained unchanged.

Although the access timestamp also changed between observations, the precise operation responsible could not be isolated because file-reading operations occurred during the experiment.

---

## 25. Stage Fourteen — Final Evidence Integrity Verification

### Command

```bash
sha256sum -c SHA256SUMS.txt
```

### Actual Observed Output

```text
investigation.txt: OK
working-copy.txt: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

### Verification Results

| Evidence | Result | Interpretation |
|---|---|---|
| investigation.txt | PASS | Contents matched the recorded reference |
| working-copy.txt | FAIL | Contents differed from the recorded reference |

### Analysis

The checksum verification mechanism successfully detected the intentional modification of the working copy.

The original evidence continued to match the recorded checksum.

The failed verification of the working copy was the expected outcome of the controlled experiment.

It represented successful detection of content modification rather than failure of the laboratory.

The new SHA-256 digest of the modified working copy was not separately captured.

---

## 26. Reconstructed Investigation Timeline

All times are recorded in WAT (UTC+1) on 5 December 2026.

| Time | Event | Evidence |
|---|---|---|
| 21:43:48 | Laboratory system time recorded | `date -Is` |
| 21:43:48.691 | Original evidence creation | Birth timestamp |
| 21:43:48.691 | Original content modification | Modification timestamp |
| 21:43:48.936 | Original recorded access | Access timestamp |
| 22:07:22.362 | Working copy creation | Birth timestamp |
| 22:07:22.584 | Working copy recorded access | Access timestamp |
| 22:10:20.751 | Working copy inode status change | Change timestamp |
| 22:20:10.122 | Working copy content modification | Modification timestamp |
| 22:20:10.122 | Working copy inode status change | Change timestamp |
| 22:20:10.632 | Working copy recorded access | Access timestamp |
| Subsequently | Original evidence checksum verified | PASS |
| Subsequently | Working copy checksum mismatch detected | FAIL |

The timeline combines observed metadata with the known laboratory command sequence.

Exact timestamps for checksum execution were not independently recorded.

---

## 27. Summary of Experimental Findings

| Operation | Inode | File Contents | SHA-256 | mtime | ctime |
|---|---|---|---|---|---|
| Create new file | New | Created | Established | Set | Set |
| Create independent copy | New | Same | Same | Preserved with `cp -p` | New |
| Change permissions | Same | Same | Same | Normally unchanged | Updated |
| Append contents | Same | Changed | Changed | Updated | Updated |

The table summarises the expected behaviours demonstrated by the laboratory operations.

---

## 28. Investigation Findings Register

### DFIR-F001 — Original Evidence Baseline Established

**Classification:** Informational

**Observation:** The original file's metadata and SHA-256 fingerprint were recorded.

**Evidence:** `stat`, `ls -li` and `sha256sum` outputs.

**Result:** Successful.

### DFIR-F002 — Independent Working Copy Identified

**Classification:** Informational

**Observation:** The working copy had a different inode number but initially produced the same SHA-256 fingerprint as the original evidence.

**Result:** Successful.

### DFIR-F003 — Metadata Modification Without Content Modification

**Classification:** Informational

**Observation:** The working copy had permissions of 0600 while its SHA-256 fingerprint remained identical to that of the original evidence.

**Result:** Consistent with permission modification without content alteration.

### DFIR-F004 — Timestamp Preservation

**Classification:** Informational

**Observation:** The working copy's modification timestamp preceded its birth timestamp.

**Assessment:** Consistent with a legitimate copying operation that preserved the source modification time.

**Result:** No evidence of malicious timestamp manipulation established.

### DFIR-F005 — Intentional Content Modification Detected

**Classification:** Controlled laboratory anomaly

**Observation:** The working copy increased from 54 bytes to 89 bytes and subsequently failed checksum verification.

**Assessment:** Consistent with the intentional append operation.

**Result:** Successful detection.

### DFIR-F006 — Original Evidence Integrity Verified

**Classification:** Informational

**Observation:** The original evidence passed final checksum verification.

**Assessment:** Its contents matched the recorded reference at the verification point.

**Result:** PASS.

---

## 29. Evidence Register

| Evidence ID | Filename | Description | Status |
|---|---|---|---|
| DFIR-001-E001 | investigation.txt | Original synthetic evidence | Checksum verified |
| DFIR-001-E002 | working-copy.txt | Independent experimental copy | Intentionally modified |
| DFIR-001-E003 | SHA256SUMS.txt | Experimental integrity manifest | Used for verification |

The metadata and terminal outputs are documented in this README.

The evidence identifiers form a basic laboratory evidence register and do not constitute a formal legal chain of custody.

---

## 30. Cryptographic Security Fundamentals

### Hashing

Hashing produces a fixed-length digest from input data.

Its primary application in this investigation was content integrity verification.

Examples:

- SHA-256.
- SHA-512.
- SHA-3.

Hashing does not provide confidentiality or independently authenticate the origin of a document.

### Encryption

Encryption transforms plaintext into ciphertext using a cryptographic algorithm and key.

Its primary purpose is confidentiality.

An authorised recipient can recover the plaintext using the appropriate key.

Examples include AES-256 and asymmetric encryption schemes.

### Digital Signatures

Digital signatures use asymmetric cryptography to provide authenticity and integrity assurances.

The signer uses a private key to generate a signature, while the recipient uses the corresponding public key to verify it.

Examples include:

- Ed25519.
- RSA-PSS.
- ECDSA.

The exact signing procedure depends on the signature algorithm.

---

## 31. Hashing, Encryption and Digital Signatures Compared

| Feature | Hashing | Encryption | Digital Signature |
|---|---|---|---|
| Primary purpose | Integrity comparison | Confidentiality | Authenticity and integrity |
| Requires a key | No, for ordinary hashing | Yes | Yes |
| Data recovery | Not designed for recovery | Possible with appropriate key | Not a data-recovery operation |
| Sender authentication | No | Not inherently | Yes, subject to key trust |
| Confidentiality | No | Yes | No |
| Example | SHA-256 | AES-256 | Ed25519 |

Authenticated encryption can additionally provide integrity and authentication properties, depending on the scheme and key management.

---

## 32. Digital Signature Verification Scenario

An investigator sends a report and its SHA-256 checksum through an insecure communication channel.

An attacker intercepts the communication, modifies the report, recalculates its checksum and forwards both to the recipient.

Ordinary checksum verification may succeed because the modified report matches the replacement checksum.

```text
Original report + Original checksum
                |
                v
          Interception
                |
                v
Modified report + Replacement checksum
                |
                v
      Checksum verification passes
```

A digital signature addresses this limitation by requiring possession of the appropriate private signing key.

```text
Investigator:

Report + Private key
         |
         v
  Digital signature

Recipient:

Report + Signature + Trusted public key
                    |
                    v
             Verify signature
                    |
                    v
              Valid / Invalid
```

An attacker who modifies the report cannot normally produce a valid replacement signature without access to the investigator's private key.

However, the recipient must establish that the public key genuinely belongs to the investigator.

A valid signature establishes authenticity relative to a trusted key, not necessarily the truthfulness of every statement in the signed document.

Digital signature implementation using OpenSSL and GPG was deferred to a future practical laboratory.

---

## 33. Investigative Principles Established

### Observation Versus Inference

An observation is information directly obtained from evidence.

An inference is an interpretation based on available observations.

For example:

- Observation: A working copy failed SHA-256 verification.
- Inference: Its contents differed from the reference.
- Corroboration: The recorded append command explains the expected difference.

A checksum mismatch alone would not establish the identity or intention of the person responsible.

### Integrity Versus Authenticity

Integrity concerns whether data matches a trusted reference.

Authenticity concerns whether data genuinely originates from its claimed source.

An ordinary checksum does not independently establish both properties.

### Integrity Versus Historical Continuity

Identical hashes at two verification points do not conclusively establish that a file was never modified between those points.

A file could have been modified and subsequently restored to its original contents.

### Metadata Versus Content

File metadata and file contents are distinct sources of investigative information.

Changes to metadata do not necessarily result in changes to file-content hashes.

---

## 34. Investigation Limitations

The following limitations were identified:

1. The investigation was conducted using synthetic evidence rather than an actual security incident.
2. No forensic disk image was acquired.
3. No hardware or software write blocker was used.
4. The original file was accessed through a live filesystem.
5. File-reading operations may have affected access timestamps.
6. Filesystem mount options governing access timestamp updates were not independently examined.
7. The system clock was not independently validated.
8. The immediate pre-permission-change metadata snapshot was not retained.
9. The initial checksum manifest verification output was not separately retained.
10. The modified working copy's new SHA-256 digest was not recorded.
11. Formal chain-of-custody procedures were not implemented.
12. Practical digital signature generation and verification were not performed.
13. No independent audit trail was examined to attribute file operations to specific processes.
14. Matching hashes establish content consistency at verification points, not uninterrupted historical integrity.
15. The GitHub repository is intended for learning documentation, not as a formal forensic evidence storage system.

These limitations are important when determining the confidence and scope of investigative conclusions.

---

## 35. Security and Professional Applications

The concepts demonstrated in this laboratory are relevant to:

| Domain | Application |
|---|---|
| Digital forensics | Evidence acquisition and integrity verification |
| Incident response | Preservation of investigation artefacts |
| SOC analysis | Event correlation and timeline reconstruction |
| Linux security | Permission and metadata examination |
| Digital investigations | Evaluation of document history |
| Cloud security | Integrity verification of exported logs |
| DevSecOps | Build artefact verification |
| Software supply-chain security | Signed releases and trusted checksums |
| Git security | Signed commits and release verification |
| Compliance | Evidence documentation and audit support |

---

## 36. Laboratory Metrics

| Metric | Result |
|---|---|
| Original evidence files | 1 |
| Experimental working copies | 1 |
| Checksum manifests | 1 |
| Original evidence size | 54 bytes |
| Modified working copy size | 89 bytes |
| Content increase | 35 bytes |
| Unique observed inode numbers | 2 |
| Controlled permission modifications | 1 |
| Controlled content modifications | 1 |
| Final checksum passes | 1 |
| Final checksum mismatches | 1 |
| Confirmed malicious incidents | 0 |
| Documented investigative findings | 6 |

---

## 37. Learning Assessment

| Assessment Category | Score |
|---|---:|
| Active recall | 37/40 |
| Evidence baseline acquisition | 20/20 |
| Metadata modification experiment | 20/20 |
| Evidence integrity verification | 20/20 |
| Final theoretical assessment | 30/30 |
| Total | 127/130 |
| Percentage | 97.69% |

The assessment represents guided laboratory learning and theoretical understanding rather than an independently administered professional certification examination.

---

## 38. Personal Reflection

This laboratory helped me understand that digital investigations require more than simply examining file contents.

Before conducting the experiment, it would have been easy to assume that a file whose modification timestamp preceded its creation timestamp had been deliberately manipulated. However, I practically observed how preserving timestamps during a copying operation could produce this condition legitimately.

I also demonstrated that two files can have identical cryptographic hashes while possessing different inode numbers, permissions and filesystem timestamps.

The permission modification experiment reinforced my understanding that changing file metadata does not necessarily change file contents.

The content modification experiment subsequently demonstrated how a checksum manifest could detect an alteration to a working copy while confirming that the original evidence still matched its reference.

Another important lesson was recognising the limitations of ordinary hashing. A checksum is only useful for integrity verification when its reference can be trusted. If both a document and its checksum are replaced, ordinary verification may not detect the substitution.

This strengthened my understanding of digital signatures, public key trust and the distinction between integrity, authenticity and confidentiality.

As I continue developing my skills in cybersecurity, digital investigations and DevSecOps, I intend to apply these principles to log preservation, incident investigation, software artefact verification and evidence-based reporting.

---

## 39. Repository Structure

The intended repository structure is:

```text
cybersecurity-investigations-labs/
└── digital-forensics/
    └── lab-001-file-metadata-and-evidence-integrity/
        ├── README.md
        ├── evidence/
        │   ├── investigation.txt
        │   └── SHA256SUMS.txt
        └── experiments/
            ├── working-copy.txt
            └── SHA256SUMS-original.txt
```

### File Descriptions

| File | Purpose |
|---|---|
| README.md | Complete investigation documentation |
| evidence/investigation.txt | Original synthetic evidence |
| evidence/SHA256SUMS.txt | Original evidence baseline adapted to the repository path |
| experiments/working-copy.txt | Intentionally modified working copy |
| experiments/SHA256SUMS-original.txt | Preserved experimental checksum manifest |

The original experimental manifest should not be overwritten to make the modified working copy pass verification.

---

## 40. Repository Evidence Verification

The following commands are proposed for verifying the evidence after repository organisation. They were not executed during the original laboratory.

From the laboratory repository root:

```bash
sha256sum -c evidence/SHA256SUMS.txt
```

The repository-specific manifest should contain:

```text
ac6cf726972e07f81102dcaa128fbbf6318272e3adf4ab80b1de7f6093a8e4eb  evidence/investigation.txt
```

Expected result:

```text
evidence/investigation.txt: OK
```

To reproduce the original experiment's checksum verification using the reorganised paths:

```bash
sed -e 's|  investigation.txt$|  evidence/investigation.txt|' \
    -e 's|  working-copy.txt$|  experiments/working-copy.txt|' \
    experiments/SHA256SUMS-original.txt | sha256sum -c -
```

Expected result:

```text
evidence/investigation.txt: OK
experiments/working-copy.txt: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

The mismatch is intentional and should remain documented.

Git does not preserve the original inode numbers, ownership or complete filesystem timestamps. The metadata recorded in this README therefore remains important to interpreting the original laboratory results.

---

## 41. Future Learning and Improvements

- [x] Linux filesystem metadata examination.
- [x] Inode analysis.
- [x] SHA-256 baseline establishment.
- [x] Independent working copy creation.
- [x] Permission modification analysis.
- [x] Content modification detection.
- [x] Checksum manifest verification.
- [x] Digital signature theoretical understanding.
- [ ] Practical digital signing with OpenSSL.
- [ ] GPG key generation and signature verification.
- [ ] Formal chain-of-custody documentation.
- [ ] Forensic disk imaging.
- [ ] Filesystem timestamp manipulation detection.
- [ ] Automated evidence acquisition using Python.
- [ ] Automated evidence integrity monitoring.
- [ ] Signed Git commits and software artefacts.
- [ ] Repository publication and verification.

---

## 42. Technical References

- [GNU Coreutils Documentation](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- Linux manual pages: `man stat`, `man cp`, `man chmod`, `man sha256sum` and `man inode`.

These references support the technical interpretation of the Linux commands used in this laboratory.

---

## 43. Conclusion

The investigation successfully demonstrated the relationship between Linux filesystem metadata, file contents and cryptographic integrity verification.

The original evidence passed final checksum verification, while the intentionally modified working copy failed verification as expected.

The laboratory established that filesystem metadata can change without affecting file-content hashes and that unusual timestamps can have legitimate operational explanations.

It also reinforced the importance of trusted integrity baselines, independent working copies, corroborating evidence and careful investigative reasoning.

The findings will serve as a foundation for future learning in digital forensics, incident response, automated evidence handling, cryptographic authentication and secure software delivery.

---

**Author:** Femi Daniel Somuyiwa

**Learning Track:** Cybersecurity & DevSecOps Mastery Programme

**Specialisation Areas:** SOC Analysis | Digital Investigations | OSINT | Linux | Python | Networking | Cloud Security | DevSecOps

**Laboratory Status:** Core learning completed

**Final Assessment:** 127/130 — 97.69%

**Ethical Notice:** All activities documented in this repository were performed within an authorised, controlled learning environment using synthetic evidence.
