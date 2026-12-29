"""Cross-platform read-only system metrics."""
import os
import platform
import shutil
import socket

import psutil


def to_gb(value):
    return value / (1024 ** 3)


def system_snapshot():
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage(os.path.abspath(os.sep))

    try:
        hostname = socket.gethostname()
    except OSError:
        hostname = "Unknown"

    temperature = "Unavailable"
    try:
        readings = psutil.sensors_temperatures()
        values = [
            entry.current
            for group in readings.values()
            for entry in group
            if entry.current is not None
        ]
        if values:
            temperature = f"{max(values):.1f} °C"
    except (AttributeError, OSError):
        pass

    disk_percent = round((disk.used / disk.total) * 100, 1) if disk.total else 0
    return {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "hostname": hostname,
        "cpu": psutil.cpu_percent(interval=None),
        "ram": memory.percent,
        "ram_used": memory.used,
        "ram_total": memory.total,
        "ram_used_gb": round(to_gb(memory.used), 2),
        "ram_total_gb": round(to_gb(memory.total), 2),
        "disk": disk_percent,
        "disk_used": disk.used,
        "disk_total": disk.total,
        "disk_used_gb": round(to_gb(disk.used), 2),
        "disk_total_gb": round(to_gb(disk.total), 2),
        "temperature": temperature,
    }
