import platform
import socket
import subprocess

def local_addresses():
    results = []
    try:
        hostname = socket.gethostname()
        for item in socket.getaddrinfo(hostname, None):
            address = item[4][0]
            if ":" not in address and not address.startswith("127."):
                if address not in results:
                    results.append(address)
    except OSError:
        pass
    return results or ["No LAN IPv4 address found"]

def dns_lookup(hostname):
    hostname = hostname.strip()
    if not hostname or any(ch.isspace() for ch in hostname):
        raise ValueError("Enter a valid hostname.")
    return sorted({item[4][0] for item in socket.getaddrinfo(hostname, None)})

def ping_host(host):
    host = host.strip()
    if not host or any(ch.isspace() for ch in host):
        raise ValueError("Enter one hostname or IP address.")
    flag = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", flag, "4", host]
    completed = subprocess.run(command, capture_output=True, text=True, timeout=12, check=False)
    return (completed.stdout or completed.stderr).strip() or "No output returned."
