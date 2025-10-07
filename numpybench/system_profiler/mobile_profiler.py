
import os
from datetime import datetime

def get_mobile_profile():
    meminfo = {}
    with open('/proc/meminfo', 'r') as f:
        for line in f:
            key, val = line.split(':')[:2]
            meminfo[key.strip()] = val.strip()

    return {
        "device_id": os.uname().nodename,
        "device_type": "MOBILE",
        "cpu": os.uname().machine,
        "ram_kb": meminfo.get('MemTotal', 'N/A'),
        "timestamp": datetime.utcnow().isoformat()
    }
