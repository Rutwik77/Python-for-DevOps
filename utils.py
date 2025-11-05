import psutil
import os

print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
print("Memory Usage:", psutil.virtual_memory().percent, "%")
print("Disk Usage:", psutil.disk_usage('/').percent, "%")
print("Network I/O:", psutil.net_io_counters().bytes_sent, "bytes sent,", psutil.net_io_counters().bytes_recv, "bytes received")
print("Battery Status:", psutil.sensors_battery().percent, "% charged" if psutil.sensors_battery() else "No battery information available")
print("Process Count:", len(psutil.pids()))


print(os.system('systeminfo'))
