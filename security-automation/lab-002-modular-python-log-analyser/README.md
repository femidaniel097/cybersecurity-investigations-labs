# AUTO-002 — Modular Python Authentication Log Analyser

## 1. Project Overview

| Attribute | Description |
|---|---|
| Project ID | AUTO-002 |
| Learning Day | Day 16 |
| Date | 3–4 December 2026 |
| Category | Cybersecurity Automation |
| Programming Language | Python |
| Environment | Ubuntu Linux — VirtualBox |
| Investigation Type | Simulated Authentication Log Analysis |
| Status | Core implementation completed; advanced testing pending |

## 2. Introduction

This project documents my practical development of a modular Python authentication log analyser as part of my Cybersecurity and DevSecOps mastery programme.

The objective was to move beyond basic Python scripting towards structured software development, reusable functions, defensive programming, automated security analysis and digital evidence integrity.

The project builds upon my previous authentication log analysis exercise (AUTO-001), introducing a more modular approach to processing security events and generating meaningful investigative reports.

All authentication records used in this exercise are synthetic and intended exclusively for educational purposes.

## 3. Learning Objectives

- Develop reusable Python functions.
- Understand parameters, arguments and return values.
- Understand local and global variable scope.
- Implement exception handling.
- Apply Python lists, dictionaries, sets and tuples.
- Understand algorithmic time and space complexity.
- Extract indicators from authentication records.
- Perform frequency analysis using dictionaries.
- Generate structured security reports.
- Conduct normal, exceptional and boundary value testing.
- Establish digital evidence integrity using SHA-256.
- Process command-line arguments.
- Understand Linux exit statuses and automation integration.

## 4. Laboratory Environment

| Component | Configuration |
|---|---|
| Host operating system | Windows |
| Guest operating system | Ubuntu Linux |
| Virtualisation platform | Oracle VirtualBox |
| Interpreter | Python 3 |
| Text editor | Nano |
| Shell | Bash |
| Evidence type | Synthetic authentication logs |
| Integrity algorithm | SHA-256 |

Working directory:

```bash
~/security-labs/day16-python-functions
```

Tools and utilities used:

- Python 3
- Bash
- Nano
- AWK
- cat
- wc
- sha256sum

## 5. Python Function Fundamentals

The initial stage involved practising independent functions for mathematical operations.

The functions included:

- Addition
- Multiplication
- Subtraction
- Division
- Percentage calculation

Example:

```python
def add(a, b):
    return a + b
```

Functions accept arguments, perform specific operations and may return results to the calling programme.

### Observed practical results

```text
Addition: 15
Multiplication: 30
Subtraction: 20
Division: 5.0
Percentage: 66.66666666666666
```

This exercise demonstrated how the return value of one function could be passed into another function.

### Key lessons

- Parameters are variables defined in a function declaration.
- Arguments are actual values supplied during a function call.
- A function without an explicit return value returns `None`.
- Printing a value is different from returning a value.
- Modular functions improve maintainability, reusability and testability.

## 6. Variable Scope

A separate practical exercise demonstrated the difference between local and global variables.

A variable defined inside a function was successfully accessed within that function but generated an error when accessed outside its scope.

Observed error:

```text
NameError: name 'total' is not defined
```

This established that variables created within a function are generally local to that function.

I also learnt Python's LEGB name resolution principle:

| Scope | Meaning |
|---|---|
| L | Local |
| E | Enclosing |
| G | Global |
| B | Built-in |

Understanding variable scope is essential when developing larger security automation programmes containing multiple functions.

## 7. Exception Handling

An initial percentage calculation function generated an exception when the denominator was zero.

Observed error:

```text
ZeroDivisionError: division by zero
```

The function was subsequently improved:

```python
def calculate_percentage(value, total):
    try:
        return (value / total) * 100
    except ZeroDivisionError:
        return None
```

The reporting logic was designed to distinguish an undefined percentage from a valid numerical percentage.

```python
if percentage is None:
    print("Failure rate: n/a")
else:
    print(f"Failure rate: {percentage:.2f}%")
```

### Observed percentage calculation results

| Input | Result |
|---|---:|
| 35 out of 250 | 14.00% |
| 0 out of 100 | 0.00% |
| 0 out of 0 | N/A |
| 80 out of 200 | 40.00% |

### Security relevance

An empty evidence source should not automatically be reported as having a zero authentication failure rate.

Returning `None` preserves the distinction between an unavailable calculation and a valid numerical result.

## 8. Python Data Structures

The exercise introduced practical applications of four fundamental Python data structures.

| Data Structure | Characteristics | Security Application |
|---|---|---|
| List | Ordered, mutable, allows duplicates | Storing authentication events |
| Dictionary | Key-value mapping | Counting indicator occurrences |
| Set | Unique elements | Identifying distinct IP addresses |
| Tuple | Ordered, immutable sequence | Representing fixed records or compound keys |

### Frequency counting exercise

```python
source_ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30"
]

counts = {}

for ip in source_ips:
    counts[ip] = counts.get(ip, 0) + 1

for ip, count in sorted(
    counts.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(f"{ip}: {count}")
```

Observed output:

```text
192.168.1.10: 4
192.168.1.20: 2
192.168.1.30: 2
```

Additional operations established:

```text
Total events: 8
First event: 192.168.1.10
Last event: 192.168.1.30
Total unique IPs: 3
```

The order of elements displayed by a set is not guaranteed.

## 9. Understanding Algorithmic Complexity

The practical exercise introduced Big O notation as a method of describing how computational work grows with input size.

| Complexity | Description | Example |
|---|---|---|
| O(1) | Constant | Accessing a list element by index |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Processing each authentication record |
| O(n log n) | Linearithmic | Efficient comparison sorting |
| O(n²) | Quadratic | Comparing every record against every other record |
| O(2ⁿ) | Exponential | Enumerating all possible subsets |

The IP extraction function has O(n) time complexity, assuming bounded record lengths, because it processes every failed authentication record once.

The frequency counting algorithm has average O(n) time complexity and O(k) additional space complexity, where k represents the number of distinct indicators.

Understanding computational complexity becomes increasingly important when analysing large security datasets.

## 10. Synthetic Authentication Dataset

The following synthetic authentication records were used as the primary evidence source.

Filename:

```text
sample_auth.log
```

Dataset:

```text
2026-12-03 08:00:01 FAILED root 192.168.1.10
2026-12-03 08:00:05 SUCCESS admin 192.168.1.50
2026-12-03 08:00:10 FAILED admin 192.168.1.20
2026-12-03 08:00:15 FAILED root 192.168.1.10
2026-12-03 08:00:20 FAILED student 192.168.1.30
2026-12-03 08:00:25 FAILED admin 192.168.1.10
2026-12-03 08:00:30 SUCCESS student 192.168.1.50
2026-12-03 08:00:35 FAILED root 192.168.1.20
2026-12-03 08:00:40 FAILED root 192.168.1.10
2026-12-03 08:00:45 FAILED student 192.168.1.30
```

### Log structure

Each record contains five whitespace-separated fields.

| Field | Python Index | Description |
|---|---:|---|
| Date | 0 | Event date |
| Time | 1 | Event time |
| Status | 2 | Authentication outcome |
| Username | 3 | Account involved |
| IP address | 4 | Source IP address |

The dataset contains ten authentication events recorded within a simulated 44-second observation window.

## 11. Modular Programme Architecture

The analyser was developed using separate functions, each responsible for a specific operation.

| Function | Responsibility |
|---|---|
| read_logs() | Read authentication records |
| filter_failures() | Identify failed authentication events |
| extract_ips() | Extract source IP addresses |
| extract_users() | Extract usernames |
| count_events() | Calculate indicator frequencies |
| calculate_percentage() | Calculate failure percentages |
| generate_report() | Generate a structured report |

Programme workflow:

```mermaid
flowchart TD
    A[sample_auth.log] --> B[read_logs]
    B --> C[filter_failures]
    C --> D[extract_ips]
    C --> E[extract_users]
    D --> F[count_events - IPs]
    E --> G[count_events - Users]
    B --> H[generate_report]
    C --> H
    F --> H
    G --> H
    H --> I[calculate_percentage]
    I --> H
    H --> J[Authentication Security Report]
```

This architecture separates evidence acquisition, filtering, extraction, aggregation and reporting.

## 12. File Reading Function

```python
def read_logs(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found.")
        return None
```

### Explanation

- `open()` opens the evidence file in read-only mode.
- UTF-8 specifies the expected text encoding.
- The context manager automatically closes the file.
- `readlines()` returns the records as a list.
- `FileNotFoundError` is handled gracefully.
- `None` indicates that the requested file could not be acquired.

### Observed output

```text
Read 10 events.
```

### Identified limitation

The function loads the entire file into memory. Large production log files would benefit from streaming records line by line.

Permission errors and invalid text encoding also require additional handling.

## 13. Failed Authentication Filtering

```python
def filter_failures(logs):
    failures = []

    for record in logs:
        field = record.split()

        if len(field) != 5:
            continue

        if field[2] == "FAILED":
            failures.append(record)

    return failures
```

### Explanation

The function processes each record and checks whether it contains the expected number of fields.

It then examines the authentication status rather than searching for the word `FAILED` anywhere within the record.

This reduces the possibility of false matches caused by unrelated text.

### Observed result

```text
Found 8 failed events.
```

### Identified limitation

Malformed records are currently skipped without being counted or reported.

A production implementation should preserve information about rejected records and report data-processing coverage.

## 14. Source IP Address Extraction

```python
def extract_ips(failures):
    ips = []

    for record in failures:
        fields = record.split()
        ips.append(fields[4])

    return ips
```

Observed output:

```text
[
    '192.168.1.10',
    '192.168.1.20',
    '192.168.1.10',
    '192.168.1.30',
    '192.168.1.10',
    '192.168.1.20',
    '192.168.1.10',
    '192.168.1.30'
]
```

The resulting list contains eight IP address occurrences representing three distinct source IP addresses.

The function assumes that its input has already passed the five-field structure check.

## 15. Username Extraction

```python
def extract_users(failures):
    users = []

    for record in failures:
        fields = record.split()
        users.append(fields[3])

    return users
```

Observed output:

```text
[
    'root',
    'admin',
    'root',
    'student',
    'admin',
    'root',
    'root',
    'student'
]
```

The function extracted eight username occurrences representing three distinct accounts.

## 16. Generic Frequency Counting Function

```python
def count_events(items):
    counts = {}

    for item in items:
        counts[item] = counts.get(item, 0) + 1

    return counts
```

This function was designed to count different types of hashable indicators without duplicating the underlying algorithm.

Example integration:

```python
ip_counts = count_events(source_ips)
user_counts = count_events(usernames)
```

Each function call creates a separate dictionary object.

Observed results:

```text
IP counts: {'192.168.1.10': 4, '192.168.1.20': 2, '192.168.1.30': 2}

Username counts: {'root': 4, 'admin': 2, 'student': 2}
```

### Distinct entities versus total occurrences

```python
len(ip_counts)
```

Result:

```text
3
```

```python
sum(ip_counts.values())
```

Result:

```text
8
```

The first operation counts distinct dictionary keys, while the second calculates the total number of recorded occurrences.

## 17. Security Report Generation

The reporting function combines the calculated statistics into a human-readable report.

The following code represents the implemented reporting logic, with the final printing instruction reconstructed from the successful terminal output.

```python
def generate_report(logs, failures, ip_counts, user_counts):
    total_events = len(logs)
    failed_events = len(failures)

    percentage = calculate_percentage(
        failed_events,
        total_events
    )

    print("=== Authentication Report ===")
    print(f"Total events: {total_events}")
    print(f"Failed events: {failed_events}")

    if percentage is None:
        print("Failure rate: n/a")
    else:
        print(f"Failure rate: {percentage:.2f}%")

    print(f"Unique IP addresses: {len(ip_counts)}")
    print(f"Unique usernames: {len(user_counts)}")

    print("\nFailed attempts by IP (highest first):")

    for ip, count in sorted(
        ip_counts.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(f"  {ip}: {count}")

    print("\nFailed attempts by username (highest first):")

    for user, count in sorted(
        user_counts.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(f"  {user}: {count}")
```

### Verified terminal output

Command:

```bash
python3 modular_analyser.py
```

Report excerpt:

```text
=== Authentication Report ===
Total events: 10
Failed events: 8
Failure rate: 80.00%
Unique IP addresses: 3
Unique usernames: 3

Failed attempts by IP (highest first):
  192.168.1.10: 4
  192.168.1.20: 2
  192.168.1.30: 2

Failed attempts by username (highest first):
  root: 4
  admin: 2
  student: 2
```

The unique IP and username counts in this report refer specifically to failed authentication events.

## 18. Investigation Findings

### Authentication event distribution

| Metric | Result |
|---|---:|
| Total authentication events | 10 |
| Failed authentication events | 8 |
| Successful authentication events | 2 |
| Authentication failure rate | 80% |
| Authentication success rate | 20% |
| Distinct source IPs associated with failures | 3 |
| Distinct usernames associated with failures | 3 |
| Confirmed real-world security incidents | 0 |

### Source IP frequency analysis

| Source IP | Failed Attempts | Percentage of Failures |
|---|---:|---:|
| 192.168.1.10 | 4 | 50% |
| 192.168.1.20 | 2 | 25% |
| 192.168.1.30 | 2 | 25% |

### Username frequency analysis

| Username | Failed Attempts | Percentage of Failures |
|---|---:|---:|
| root | 4 | 50% |
| admin | 2 | 25% |
| student | 2 | 25% |

The source IP `192.168.1.10` recorded the highest number of authentication failures.

The `root` account recorded the highest number of failed authentication attempts.

These observations alone do not establish malicious activity.

## 19. IP Address and Username Correlation

Independent frequency counts do not necessarily establish relationships between indicators.

Although `192.168.1.10` and `root` each recorded four failures, only three events involved both indicators.

Manual correlation of the original dataset produced the following results:

| Source IP | root | admin | student | Total |
|---|---:|---:|---:|---:|
| 192.168.1.10 | 3 | 1 | 0 | 4 |
| 192.168.1.20 | 1 | 1 | 0 | 2 |
| 192.168.1.30 | 0 | 0 | 2 | 2 |
| **Total** | **4** | **2** | **2** | **8** |

### Investigative lesson

Matching frequencies do not establish correlation or attribution.

An investigator must examine individual records and relationships before attributing activities to particular sources.

Automated IP-to-username correlation remains a future enhancement.

## 20. Security Event Interpretation

An authentication failure rate of 80% may warrant investigation in a production environment, but it is insufficient to confirm a brute-force attack.

Possible explanations for elevated authentication failures include:

- Brute-force attempts.
- Password spraying.
- Expired service-account credentials.
- Incorrect application configuration.
- Authentication backend outages.
- Legitimate users entering incorrect passwords.
- Small or unrepresentative datasets.

Additional investigative requirements would include:

- Authentication attempt frequency over time.
- Source IP reputation and network context.
- Historical authentication baselines.
- Targeted account privileges.
- Successful authentication following repeated failures.
- Correlation with independent system and network logs.

Because this dataset is synthetic, no actual security incident was established.

## 21. Digital Evidence Integrity

Before additional software testing, a SHA-256 integrity baseline was established for the original authentication log.

Commands executed:

```bash
pwd
sha256sum sample_auth.log
wc -l sample_auth.log
```

Observed output:

```text
/home/dansom/security-labs/day16-python-functions

5c36537bad01bb603c4ec36a2e4e1db2cc5fd50419cda803b768aebffb5e82f4  sample_auth.log

10 sample_auth.log
```

### Evidence register

| Attribute | Value |
|---|---|
| Evidence ID | AUTO-002-E001 |
| Filename | sample_auth.log |
| Evidence type | Synthetic authentication records |
| Record count | 10 |
| Hash algorithm | SHA-256 |
| Initial verification | Successful |
| Final post-testing verification | Pending |

SHA-256 fingerprint:

```text
5c36537bad01bb603c4ec36a2e4e1db2cc5fd50419cda803b768aebffb5e82f4
```

### Integrity manifest creation

```bash
sha256sum sample_auth.log > SHA256SUMS.txt
```

### Integrity verification

```bash
sha256sum -c SHA256SUMS.txt
```

Observed output:

```text
sample_auth.log: OK
```

### Evidence integrity considerations

Matching SHA-256 fingerprints provide strong evidence that the file contents are identical at the verification points.

However, hashing does not independently establish:

- Authenticity of the evidence source.
- Truthfulness of recorded information.
- Accuracy of timestamps.
- Completeness of the dataset.
- Whether temporary modifications occurred between verification points.

Evidence integrity must be supported by trustworthy acquisition procedures and independent corroboration.

## 22. Software Testing Methodology

The analyser was tested using different input conditions to assess its reliability.

Testing categories included:

- Normal-input testing.
- Exceptional-input testing.
- Boundary value testing.
- Evidence integrity verification.

### Test T001 — Normal dataset

Input:

```text
sample_auth.log
```

Observed results:

```text
Total events: 10
Failed events: 8
Failure rate: 80.00%
```

Result: PASS.

### Test T002 — Missing file

The programme's input filename was temporarily changed to:

```python
logs = read_logs("nonexistent_auth.log")
```

Observed output:

```text
Error: file 'nonexistent_auth.log' not found.
Could not analyse logs.
```

Result: PASS.

The programme handled the missing evidence source without an unhandled exception.

### Test T003 — Empty file

Input:

```text
empty_auth.log
```

Observed output:

```text
=== Authentication Report ===
Total events: 0
Failed events: 0
Failure rate: n/a
Unique IP addresses: 0
Unique usernames: 0

Failed attempts by IP (highest first):

Failed attempts by username (highest first):
```

Result: PASS.

The programme correctly handled an empty dataset without producing a division-by-zero error or a misleading 0% failure rate.

## 23. Linux AWK and Test Dataset Generation

Separate test datasets were generated from the original authentication records using AWK.

### Extract successful authentication events

```bash
awk '$3 == "SUCCESS"' sample_auth.log > success_only.log
```

### Extract failed authentication events

```bash
awk '$3 == "FAILED"' sample_auth.log > failed_only.log
```

### Verify generated datasets

```bash
cat success_only.log
cat failed_only.log
wc -l success_only.log failed_only.log
```

Observed record counts:

```text
 2 success_only.log
 8 failed_only.log
10 total
```

### Python indexing versus AWK field numbering

| Record Field | Python | AWK |
|---|---|---|
| Date | fields[0] | $1 |
| Time | fields[1] | $2 |
| Status | fields[2] | $3 |
| Username | fields[3] | $4 |
| IP address | fields[4] | $5 |

Python list indexing begins at zero, whereas AWK field numbering begins at one.

### Evidence preservation

The original evidence file was used as an input source while derived datasets were written to separate filenames.

The `>` operator overwrites or creates an output file, whereas `>>` appends output.

Accidentally redirecting output to the original evidence filename could truncate and destroy the original contents.

## 24. Boundary Value Testing

### Test T004 — Successful events only

Input:

```text
success_only.log
```

Observed output:

```text
=== Authentication Report ===
Total events: 2
Failed events: 0
Failure rate: 0.00%
Unique IP addresses: 0
Unique usernames: 0
```

Result: PASS.

### Test T005 — Failed events only

Input:

```text
failed_only.log
```

Observed output:

```text
=== Authentication Report ===
Total events: 8
Failed events: 8
Failure rate: 100.00%
Unique IP addresses: 3
Unique usernames: 3

Failed attempts by IP (highest first):
  192.168.1.10: 4
  192.168.1.20: 2
  192.168.1.30: 2

Failed attempts by username (highest first):
  root: 4
  admin: 2
  student: 2
```

Result: PASS.

### Boundary testing summary

| Dataset | Total Events | Failed Events | Failure Rate |
|---|---:|---:|---:|
| Empty file | 0 | 0 | N/A |
| Successful events only | 2 | 0 | 0.00% |
| Original dataset | 10 | 8 | 80.00% |
| Failed events only | 8 | 8 | 100.00% |

The exercise established the mathematical and investigative difference between an undefined percentage and a valid zero percentage.

## 25. Command-Line Argument Handling

Repeatedly editing the Python source code to change input filenames was identified as an inefficient testing method.

Python's `sys.argv` was introduced to improve programme usability.

A separate practice script was created.

Filename:

```text
arguments_practice.py
```

Implementation:

```python
import sys

print("Arguments:", sys.argv)
print("Number of arguments:", len(sys.argv))
print("Script name:", sys.argv[0])
```

### Experiment 1 — No filename argument

```bash
python3 arguments_practice.py
```

Observed output:

```text
Arguments: ['arguments_practice.py']
Number of arguments: 1
Script name: arguments_practice.py
```

### Experiment 2 — One filename argument

```bash
python3 arguments_practice.py sample_auth.log
```

Observed output:

```text
Arguments: ['arguments_practice.py', 'sample_auth.log']
Number of arguments: 2
Script name: arguments_practice.py
```

### Experiment 3 — Multiple filename arguments

```bash
python3 arguments_practice.py sample_auth.log failed_only.log
```

Observed output:

```text
Arguments: ['arguments_practice.py', 'sample_auth.log', 'failed_only.log']
Number of arguments: 3
Script name: arguments_practice.py
```

### Experiment 4 — Filename containing spaces

```bash
python3 arguments_practice.py "authentication report.log"
```

Observed output:

```text
Arguments: ['arguments_practice.py', 'authentication report.log']
Number of arguments: 2
Script name: arguments_practice.py
```

Quoting allows the shell to pass a filename containing spaces as a single argument.

## 26. Command-Line Interface Integration

The analyser was subsequently extended with argument validation.

The initial implementation correctly retrieved the filename from `sys.argv[1]` but continued passing a hard-coded filename to `read_logs()`.

Initial issue:

```python
filename = sys.argv[1]

logs = read_logs("sample_auth.log")
```

Recommended correction:

```python
filename = sys.argv[1]

logs = read_logs(filename)
```

### Proposed corrected execution section

```python
import sys

if len(sys.argv) != 2:
    print("Usage: python3 modular_analyser.py <logfile>")
    sys.exit(1)

filename = sys.argv[1]

logs = read_logs(filename)

if logs is None:
    print("Could not analyse logs.")
    sys.exit(1)

failures = filter_failures(logs)

ip_counts = count_events(extract_ips(failures))

user_counts = count_events(extract_users(failures))

generate_report(
    logs,
    failures,
    ip_counts,
    user_counts
)
```

The function definitions must appear before this execution section.

The corrected CLI integration is documented as a proposed improvement because its final execution output has not yet been verified.

### Intended future usage

```bash
python3 modular_analyser.py sample_auth.log
```

```bash
python3 modular_analyser.py success_only.log
```

```bash
python3 modular_analyser.py failed_only.log
```

## 27. Exit Status and Bash Automation

The exercise also introduced programme exit statuses.

| Exit Status | Conventional Meaning |
|---|---|
| 0 | Successful execution |
| 1 | General failure |
| Other non-zero values | Application-specific errors or abnormal termination |

Python can explicitly terminate a programme using:

```python
sys.exit(1)
```

Bash can inspect the exit status of the preceding command using:

```bash
echo $?
```

### Future automation example

```bash
if python3 modular_analyser.py sample_auth.log; then
    echo "Analysis completed successfully."
else
    echo "Analysis failed."
fi
```

This example illustrates a future integration and was not executed during the documented session.

Exit statuses are important for:

- Bash automation.
- Scheduled security monitoring.
- CI/CD pipelines.
- Automated software testing.
- Incident response workflows.
- AI-assisted security automation.

## 28. Troubleshooting Register

| Issue | Cause | Resolution or Recommendation |
|---|---|---|
| NameError | Accessing a local variable outside its scope | Return the value or use appropriate scope |
| ZeroDivisionError | Dividing by zero | Handle the exception and return None |
| TypeError | Applying numerical formatting to None | Check for None before formatting |
| Incorrect None representation | Returning the string "None" | Return the actual None object |
| KeyError | Accessing an uninitialised dictionary key | Use dictionary.get() with a default |
| FileNotFoundError | Requested evidence file unavailable | Handle exception and stop analysis |
| Potential IndexError | Accessing fields or arguments without validation | Validate collection length |
| Hard-coded filename | CLI argument retrieved but not used | Pass filename to read_logs() |
| Incomplete investigative correlation | Comparing independent frequency counts | Examine individual event relationships |
| Redundant report output | Development debugging statements retained | Remove unnecessary print statements |

## 29. Software Testing Register

| Test ID | Test Condition | Status |
|---|---|---|
| T001 | Normal authentication dataset | PASS |
| T002 | Missing file | PASS |
| T003 | Empty file | PASS |
| T004 | Successful events only | PASS |
| T005 | Failed events only | PASS |
| T006 | Malformed authentication records | Pending |
| T007 | Unknown authentication status | Pending |
| T008 | Invalid IP address | Pending |
| T009 | Unreadable evidence file | Pending |
| T010 | Final post-testing integrity verification | Pending |

Five of the ten planned test cases were successfully completed.

Additional testing was deferred to subsequent learning sessions to maintain a sustainable learning schedule.

## 30. Data Quality and Statistical Accuracy

The current implementation calculates the failure percentage using the total number of lines returned by `read_logs()`.

This creates a potential statistical limitation when malformed records are present.

For example, consider a hypothetical dataset containing:

- 15 total records.
- 10 valid records.
- 5 malformed records.
- 8 failed authentication events.

The current implementation would calculate:

```text
8 / 15 × 100 = 53.33%
```

However, the correct failure rate among valid records would be:

```text
8 / 10 × 100 = 80.00%
```

Data-processing coverage would be:

```text
10 / 15 × 100 = 66.67%
```

A future implementation should report valid records, rejected records, successful events, failed events and unknown authentication statuses separately.

This hypothetical limitation was identified through theoretical assessment and has not yet been practically tested.

## 31. Cybersecurity Applications

The skills developed during this project are applicable to:

| Domain | Application |
|---|---|
| SOC Analysis | Authentication event triage |
| Digital Investigations | Evidence processing and correlation |
| Incident Response | Identifying suspicious authentication patterns |
| Threat Hunting | Extracting and aggregating indicators |
| Linux Administration | Automated system log monitoring |
| Security Engineering | Developing reusable analytical tools |
| DevSecOps | Integrating security checks into automated workflows |
| AI-Assisted Cybersecurity | Providing structured data to analytical agents |

## 32. MITRE ATT&CK Context

The analyser may support preliminary investigations into authentication-related activity associated with the following techniques.

| Technique | Description |
|---|---|
| T1110 | Brute Force |
| T1110.001 | Password Guessing |
| T1110.003 | Password Spraying |
| T1078 | Valid Accounts |

These mappings represent potential investigative use cases.

The synthetic dataset does not establish that any of these techniques were actually performed.

## 33. Current Limitations

The analyser is functional for the controlled synthetic dataset but is not yet production-ready.

Identified limitations include:

- Entire evidence file loaded into memory.
- Fixed five-field authentication record format.
- Malformed records silently skipped.
- No validation of IP address syntax.
- No validation of timestamps.
- Unknown authentication statuses not explicitly classified.
- Limited exception handling.
- No automated IP-to-username correlation.
- No configurable detection thresholds.
- No automated unit tests.
- Reporting logic directly prints results.
- Final CLI integration not yet verified.
- Final evidence integrity verification pending.

## 34. Future Enhancements

The following improvements have been deferred to future programming and cybersecurity automation sessions:

- [ ] Complete and verify command-line argument integration.
- [ ] Implement structured record validation.
- [ ] Validate IP addresses using Python's ipaddress module.
- [ ] Account for malformed and unknown-status records.
- [ ] Handle permission and encoding errors.
- [ ] Implement memory-efficient streaming analysis.
- [ ] Introduce argparse for professional CLI development.
- [ ] Automate IP and username correlation.
- [ ] Return structured analytical dictionaries.
- [ ] Export results in JSON and CSV formats.
- [ ] Implement automated unit testing.
- [ ] Introduce configurable detection thresholds.
- [ ] Integrate with Bash automation.
- [ ] Integrate automated testing with GitHub Actions.
- [ ] Explore dashboard and SIEM integration.
- [ ] Explore AI-agent integration.
- [ ] Perform final SHA-256 evidence verification.

## 35. Proposed Repository Structure

```text
lab-002-modular-python-log-analyser/
├── README.md
├── modular_analyser.py
├── sample_auth.log
├── SHA256SUMS.txt
├── practice/
│   ├── functions_practice.py
│   ├── scope_practice.py
│   ├── exception_practice.py
│   ├── data_structures.py
│   └── arguments_practice.py
└── tests/
    ├── empty_auth.log
    ├── success_only.log
    └── failed_only.log
```

This is the recommended repository organisation. It does not represent a verified listing of files already uploaded to GitHub.

## 36. Key Lessons Learned

### Programming

- Functions should have clearly defined responsibilities.
- Returning values enables reusable programme logic.
- Exception handling improves reliability.
- Data structures should be selected according to the problem being solved.
- Generic algorithms reduce unnecessary code duplication.
- Algorithmic complexity matters when processing large datasets.

### Software Engineering

- Working software is not necessarily reliable software.
- Testing should include normal, exceptional and boundary conditions.
- Input validation is essential.
- Calculation should ideally be separated from presentation.
- Command-line arguments improve programme usability.
- Structured output supports integration with other applications.

### Digital Investigations

- Absence of evidence does not establish absence of activity.
- Matching frequencies do not establish correlation.
- Authentication failures do not automatically establish malicious activity.
- Data quality affects the reliability of investigative conclusions.
- Evidence integrity is different from authenticity and accuracy.
- Investigative conclusions require contextual analysis and corroboration.

### Linux Administration

- AWK supports efficient field-based text processing.
- Shell redirection must be used carefully when handling evidence.
- Exit statuses support automated decision-making.
- Quoting preserves filenames containing spaces.

## 37. Personal Reflection

This project was one of my most extensive practical Python learning exercises so far.

Rather than simply developing a script that produces an output, I explored the underlying programming concepts, investigated errors, implemented reusable functions and tested the behaviour of the programme under different conditions.

The exercise also demonstrated how programming, Linux administration, software engineering, SOC analysis and digital investigations complement one another.

One of my most important lessons was that security automation must produce reliable and interpretable results, not merely technically successful outputs.

I also recognised the importance of balancing learning depth with a sustainable pace. Advanced improvements have therefore been deferred to future sessions instead of attempting to cover every related concept within a single learning day.

## 38. Learning Assessment

| Metric | Result |
|---|---:|
| Recorded cumulative assessment | 666/710 |
| Recorded cumulative percentage | 93.80% |
| Python functions developed | 7 |
| Planned test cases passed | 5/10 |
| Original authentication records | 10 |
| Evidence integrity baselines established | 1 |
| Confirmed real-world security incidents | 0 |

The assessment score reflects guided learning exercises and is not an external certification or professional examination result.

## 39. Conclusion

The AUTO-002 project successfully demonstrated the development of a modular Python authentication log analyser capable of reading records, filtering failed authentication events, extracting indicators, calculating frequencies and generating structured security reports.

The programme successfully passed normal-input, missing-file, empty-file and boundary value tests.

A SHA-256 integrity baseline was also established and initially verified for the original synthetic authentication dataset.

Although advanced validation, final integrity verification and CLI integration testing remain outstanding, the project provides a practical foundation for future security automation, SOC analysis, digital investigations and DevSecOps development.

---

**Project:** AUTO-002 — Modular Python Authentication Log Analyser

**Author:** Femi Daniel Somuyiwa

**Learning Track:** Cybersecurity & DevSecOps

**Focus Areas:** Python | Linux | SOC Analysis | Digital Investigations | Security Automation | Software Engineering

**Status:** Core learning objectives completed — advanced enhancements deferred.
