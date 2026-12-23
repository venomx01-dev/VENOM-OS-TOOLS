import platform
import psutil
import shutil
import socket





def to_gb(value):
    return value / (1024 ** 3)




def system_snapshot():
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage("/")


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
            temperature = f"{max(values):.1f} `C"


    except (AttributeError, OSError):
        pass


    return {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "hostname": hostname,
        "cpu": psutil.cpu_percent(interval=None),


        #RAM
        "ram": memory.percent,
        "ram_used": memory.used,
        "ram_total": memory.total,
        "ram_used_gb": round(memory.used / (1024**3),2),
        "ram_total_gb": round(memory.total / (1024**3),2),


        #Storage
        "disk": round((disk.used / disk.total) * 100, 1) if disk.total else 0,
        "disk_used": disk.used,
        "disk_total": disk.total,
        "disk_used_gb": round(disk.used / (1024**3),2),
        "disk_total_gb": round(disk.total / (1024**3),2),


        "temperature": temperature
    }
