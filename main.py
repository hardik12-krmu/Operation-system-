
import subprocess
import os
from datetime import datetime

from cpu import fcfs, sjf, round_robin
from memory import fifo, lru
from deadlock import bankers
from disk import disk_fcfs, sstf
from analysis import performance_analysis

os.makedirs("outputs", exist_ok=True)
LOG_FILE = "outputs/osim.log"


def log_activity(activity):
    with open(LOG_FILE, "a") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{time} - {activity}\n")


def system_info():
    print("\nRunning Bash System Information...\n")
    subprocess.run(["bash", "sysinfo.sh"])
    log_activity("System Information checked")


def show_logs():
    print("\nRunning Bash Log Summary...\n")
    subprocess.run(["bash", "log_summary.sh"])


while True:
    print("\n================================")
    print("       OSim - OS Simulator")
    print("================================")
    print("1. FCFS CPU Scheduling")
    print("2. SJF CPU Scheduling")
    print("3. Round Robin CPU Scheduling")
    print("4. FIFO Page Replacement")
    print("5. LRU Page Replacement")
    print("6. Banker's Algorithm")
    print("7. FCFS Disk Scheduling")
    print("8. SSTF Disk Scheduling")
    print("9. System Information (Bash)")
    print("10. Activity Log Summary (Bash)")
    print("11. Performance Analysis")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        log_activity("FCFS CPU Scheduling selected")
        fcfs()
    elif choice == "2":
        log_activity("SJF CPU Scheduling selected")
        sjf()
    elif choice == "3":
        log_activity("Round Robin CPU Scheduling selected")
        round_robin()
    elif choice == "4":
        log_activity("FIFO Page Replacement selected")
        fifo()
    elif choice == "5":
        log_activity("LRU Page Replacement selected")
        lru()
    elif choice == "6":
        log_activity("Banker's Algorithm selected")
        bankers()
    elif choice == "7":
        log_activity("FCFS Disk Scheduling selected")
        disk_fcfs()
    elif choice == "8":
        log_activity("SSTF Disk Scheduling selected")
        sstf()
    elif choice == "9":
        system_info()
    elif choice == "10":
        show_logs()
    elif choice == "11":
        log_activity("Performance Analysis selected")
        performance_analysis()
    elif choice == "12":
        print("Thank you for using OSim!")
        break
    else:
        print("Invalid choice! Please try again.")
