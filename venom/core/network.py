"""Safe, local network diagnostics for hosts the user is authorized to test."""
import platform
import socket
import subprocess


def _validate_host(host):
    host = host.strip()
    if (
        not host
        or len(host) > 253
        or host.startswith("-")
        or any(ch.isspace() or ord(ch) < 32 for ch in host)
    ):
        raise ValueError("Enter one valid hostname or IP address.")
    return host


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
    hostname = _validate_host(hostname)
    return sorted({item[4][0] for item in socket.getaddrinfo(hostname, None)})


def ping_host(host):
    host = _validate_host(host)
    flag = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", flag, "4", host]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=12, check=False
        )
    except FileNotFoundError as exc:
        raise RuntimeError("The ping utility is not installed or not on PATH.") from exc
    except subprocess.TimeoutExpired:
        raise TimeoutError("Ping timed out after 12 seconds.") from None
    return (completed.stdout or completed.stderr).strip() or "No output returned."
