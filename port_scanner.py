import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor

# Get target IP address
target = input("🟢 Enter your target IP: ")

# Validate the IP address
try:
    ipaddress.IPv4Address(target)
except ipaddress.AddressValueError:
    print("Invalid IPv4 address!")
    exit()

print(f"\nScanning {target}.......")
print("-" * 45)


def let_scan(port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)

            connect = s.connect_ex((target, port))

            if connect == 0:
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    service = "Unknown service"

                return f"[+] Port {port} OPEN - {service}"

    except OSError:
        pass

    return None


# Scan ports 1–1024
ports = range(1, 1025)

# Use 100 threads
with ThreadPoolExecutor(max_workers=100) as executor:
    results = executor.map(let_scan, ports)

    for result in results:
        if result:
            print(result)

print("-" * 45)
print("🔒 Scan complete!")
