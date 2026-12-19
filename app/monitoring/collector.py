"""Live host telemetry collector. Metrics describe the machine running this process."""
from datetime import datetime, timezone
import psutil

def collect_metrics() -> dict:
    cpu = psutil.cpu_percent(interval=0.2)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    net = psutil.net_io_counters()
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "cpu_percent": round(float(cpu), 2),
        "memory_percent": round(float(memory.percent), 2),
        "memory_available_mb": round(memory.available / (1024 ** 2), 2),
        "disk_percent": round(float(disk.percent), 2),
        "network_bytes_sent": int(net.bytes_sent),
        "network_bytes_recv": int(net.bytes_recv),
    }
