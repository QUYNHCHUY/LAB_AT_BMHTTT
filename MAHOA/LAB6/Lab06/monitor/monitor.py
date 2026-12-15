
import psutil
import time
import logging
from pathlib import Path

# Duong dan thu muc monitor
BASE = Path(__file__).resolve().parent
LOG_FILE = BASE / "system_monitor.log"

# Cau hinh ghi nhat ky
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    filemode="w",
    encoding="utf-8"
)

print("======================================")
print("       LAB 6 - SYSTEM MONITOR")
print("======================================")
print("Bat dau giam sat he thong...")

# Lay 3 mau giam sat
for sample in range(1, 4):

    # Lay thong tin CPU, RAM va Disk
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage(BASE.anchor).percent

    # Lay thong tin mang
    net = psutil.net_io_counters()
    bytes_sent = net.bytes_sent
    bytes_recv = net.bytes_recv

    # Lay danh sach tien trinh dang chay
    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            info = process.info
            processes.append(info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    # Sap xep tien trinh theo muc su dung RAM
    processes.sort(
        key=lambda item: item["memory_percent"] or 0,
        reverse=True
    )

    # Tao thong tin mau giam sat
    message = (
        f"Sample {sample} | "
        f"CPU: {cpu}% | "
        f"Memory: {ram}% | "
        f"Disk: {disk}% | "
        f"Sent: {bytes_sent} bytes | "
        f"Recv: {bytes_recv} bytes"
    )

    print("\n" + message)
    logging.info(message)

    # Ghi toi da 5 tien trinh
    print("Top 5 processes:")
    logging.info("Top 5 processes:")

    for process in processes[:5]:

        memory = process["memory_percent"] or 0

        process_info = (
            f"PID: {process['pid']} | "
            f"Name: {process['name']} | "
            f"Memory: {memory:.2f}%"
        )

        print(process_info)
        logging.info(process_info)

    # Cach nhau 10 giay giua cac mau
    if sample < 3:
        time.sleep(10)

print("\n======================================")
print("Da hoan thanh 3 mau giam sat.")
print("Saved: system_monitor.log")
print("======================================")
