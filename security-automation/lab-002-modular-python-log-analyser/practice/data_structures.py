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

for ip, count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
    print(f"{ip}: {count}")

print("Total events:", len(source_ips))
print("First event:", source_ips[0])
print("Last event:", source_ips[-1])

unique_ips = set(source_ips)

print("Unique IP addresses:", unique_ips)
print("Total unique IPs:", len(unique_ips))
