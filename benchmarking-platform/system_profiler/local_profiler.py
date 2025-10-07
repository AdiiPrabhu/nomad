import psutil
import platform
import torch
from datetime import datetime

def get_local_profile():
    ram = psutil.virtual_memory()
    cpu_freq = psutil.cpu_freq()

    return {
        "device_id": platform.node(),
        "device_type": "Laptop-CPU" if not torch.cuda.is_available() else "Laptop-GPU",
        "os": platform.system(),
        "compute_device": "cuda" if torch.cuda.is_available() else "cpu",
        "cpu": platform.processor(),
        "cpu_cores": psutil.cpu_count(logical=False),
        "cpu_threads": psutil.cpu_count(logical=True),
        "cpu_freq_mhz": cpu_freq.max,
        "ram_total_mb": int(ram.total / (1024 * 1024)),
        "timestamp": datetime.utcnow().isoformat()
    }
