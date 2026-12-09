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
  print("\nIP addresses requiring investigation:")
  for ip, count in sorted_ips:
    if count>=3:
      print(f" {ip}")

logs = read_logs("authentication.log")
failures = filter_failures(logs)
ip_counts = count_events(extract_ips(failures))
generate_report(logs, failures, ip_counts)
