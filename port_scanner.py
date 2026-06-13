import socket

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS"
}

target = input("Enter Target IP or Hostname: ")

print(f"\nScanning {target}...")
print("-" * 30)

open_ports = []

for port in common_ports:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} ({common_ports[port]}) is OPEN")
            open_ports.append(port)

        s.close()

    except:
        pass

print("\n" + "-" * 30)
print("Scan Complete!")
print("Open Ports Found:", open_ports)