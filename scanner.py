import socket
import datetime
import threading

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    80: "HTTP",
    135: "Windows RPC",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5000: "Flask/Custom App",
    5040: "Windows Service",
    8080: "HTTP Alt"
}

open_ports = []
lock = threading.Lock()

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            with lock:
                open_ports.append(port)
                print(f"[OPEN] Port {port} --> {service}")
    except:
        pass

def scan(host, start_port, end_port):
    print(f"\n{'='*50}")
    print(f"Scanning {host}")
    print(f"Ports: {start_port} - {end_port}")
    print(f"Started: {datetime.datetime.now()}")
    print(f"{'='*50}\n")

    threads = []
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(host, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"\n{'='*50}")
    print(f"Scan complete. {len(open_ports)} open ports found.")
    print(f"Open ports: {sorted(open_ports)}")
    print(f"Finished: {datetime.datetime.now()}")
    print(f"{'='*50}\n")

if __name__ == '__main__':
    host = input("Enter host to scan (e.g. 127.0.0.1): ")
    start = int(input("Start port: "))
    end = int(input("End port: "))
    scan(host, start, end)