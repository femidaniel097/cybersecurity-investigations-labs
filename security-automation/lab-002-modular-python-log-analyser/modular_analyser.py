import sys


def read_logs(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found.")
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


def extract_usernames(failures):
    users = []
    for record in failures:
        fields = record.split()
        users.append(fields[3])
    return users


def count_events(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def calculate_percentage(value, total):
    try:
        return (value / total) * 100
    except ZeroDivisionError:
        return None


def generate_report(logs, failures, ip_counts, user_counts):
    total_events = len(logs)
    failed_events = len(failures)
    percentage = calculate_percentage(failed_events, total_events)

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
    for ip, count in sorted(ip_counts.items(), key=lambda item: item[1], reverse=True):
        print(f"  {ip}: {count}")

    print("\nFailed attempts by username (highest first):")
    for user, count in sorted(user_counts.items(), key=lambda item: item[1], reverse=True):
        print(f"  {user}: {count}")

if len(sys.argv) != 2:
    print("Usage: python3 modular_analyser.py <logfile>")
    sys.exit(1)

filename = sys.argv[1]


logs = read_logs("sample_auth.log")

if logs is None:
    print("Could not analyse logs.")
    sys.exit(1)
    
failures = filter_failures(logs)
ip_counts = count_events(extract_ips(failures))
user_counts = count_events(extract_usernames(failures))

    # existing prints kept until the report is verified
print(f"Failed events: {len(failures)}")
print(ip_counts)

generate_report(logs, failures, ip_counts, user_counts)
