import psutil
import datetime
import logging

# Setup logging
logging.basicConfig(
    filename='health_monitor.log',
    level=logging.WARNING,
    format='%(asctime)s - %(message)s'
)
# CPU Check
def check_cpu():
    cpu_percent = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_percent}%")
    if cpu_percent > 80:
        print("ALERT: CPU usage is too high!")
        logging.warning(f"ALERT: CPU usage is too high! Current: {cpu_percent}%")
    return cpu_percent
# Memory Check
def check_memory():
    memory = psutil.virtual_memory()
    memory_percent = memory.percent
    print(f"Memory Usage: {memory_percent}%")
    if memory_percent > 80:
        print("ALERT: Memory usage is too high!")
        logging.warning(f"ALERT: Memory usage is too high! Current: {memory_percent}%")
    return memory_percent
# Disk Check
def check_disk():
    disk = psutil.disk_usage('/')
    disk_percent = disk.percent
    print(f"Disk Usage: {disk_percent}%")
    if disk_percent > 80:
        print("ALERT: Disk space is too high!")
        logging.warning(f"ALERT: Disk space is too high! Current: {disk_percent}%")
    return disk_percent
# Process Check
def check_processes():
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'status']):
        processes.append(proc.info)
    print(f"Running Processes: {len(processes)}")
    if len(processes) > 200:
        print("ALERT: Too many processes running!")
        logging.warning(f"ALERT: Too many processes running! Current: {len(processes)}")
    return processes
# Main function
def main():
    print("=" * 40)
    print(f"System Health Check")
    print(f"Time: {datetime.datetime.now()}")
    print("=" * 40)
    
    check_cpu()
    check_memory()
    check_disk()
    check_processes()
    
    print("=" * 40)
    print("Health Check Complete")

if __name__ == "__main__":
    main()