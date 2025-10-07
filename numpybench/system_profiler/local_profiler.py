
import psutil
import platform
from datetime import datetime

def get_local_profile(device='cpu'):
    ram = psutil.virtual_memory()
    return {
        "device_id": platform.node(),
        "device_type": device.upper(),
        "cpu": platform.processor(),
        "cores": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(logical=True),
        "ram_mb": int(ram.total / 1024 / 1024),
        "timestamp": datetime.utcnow().isoformat(),
    }
