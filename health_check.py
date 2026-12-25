import socket
import shutil

name = socket.gethostname()
print("Host name:", name)

disk = shutil.disk_usage("/")
used = 100 * disk.used / disk.total
print("Disk used:", round(used, 1), "%")

info = {}
with open("/proc/meminfo") as f:
    for line in f: 
        key, value = line.split(":")
        info[key] = int(value.split()[0])

used = 100 * (1 - info["MemAvailable"] / info["MemTotal"])
print("Memory used:", round(used, 1), "%")

import subprocess

result = subprocess.run(["ping", "-c", "1", "-w", "2", "8.8.8.8"], capture_output=True)
if result.returncode == 0:
    print("Internet: reachable")
else:
    print("Internet: no ping reply")

