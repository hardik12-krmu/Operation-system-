
# OSim – Operating System Simulator

OSim is a menu-driven application developed using Python and Bash to simulate major operating system resource-management algorithms.

The project demonstrates how operating systems manage CPU scheduling, memory, disk operations, and deadlock situations through simple interactive simulations.

## Features

### 1. CPU Scheduling
- First Come First Serve (FCFS)
- Shortest Job First (SJF)
- Round Robin (RR)

### 2. Memory Management
- FIFO Page Replacement
- LRU Page Replacement

### 3. Deadlock Management
- Banker's Algorithm
- Safe state detection
- Safe sequence generation

### 4. Disk Scheduling
- FCFS Disk Scheduling
- SSTF Disk Scheduling
- Total head movement calculation

### 5. Bash Integration
- System information using Bash
- Disk information
- Activity log summary

### 6. Performance Analysis
- Comparison of FIFO and LRU page replacement
- Comparison of FCFS and SSTF disk scheduling
- Identification of better-performing algorithms for the test data

### 7. Activity Logging
- Records selected operations
- Stores activity history in a log file
- Displays recent activities

## Technologies Used

- Python
- Bash Scripting
- Git and GitHub

## Project Structure

```text
OSim/
│
├── main.py
├── cpu.py
├── memory.py
├── deadlock.py
├── disk.py
├── analysis.py
├── sysinfo.sh
├── log_summary.sh
│
└── outputs/
    └── osim.log
```

## Requirements

- Python 3.x
- Git Bash (Windows users)
- Visual Studio Code (recommended)

## How to Run

**Step 1: Clone the repository**

```bash
git clone https://github.com/pushpkumar1257-code/OSim-OS-Simulator.git
```

**Step 2: Open the project folder**

```bash
cd OSim-OS-Simulator
```

**Step 3: Run the application**

```bash
python main.py
```

**Step 4: Select an option**

Choose an algorithm or feature from the interactive menu and follow the instructions displayed in the terminal.

## Learning Outcomes

- Understanding CPU scheduling algorithms.
- Learning memory and page replacement techniques.
- Understanding deadlock prevention concepts through Banker's Algorithm.
- Understanding disk scheduling and head movement.
- Integrating Python with Bash scripts.
- Comparing algorithm performance.
- Working with Git and GitHub.

## Project Information

**Project Name:** OSim – Operating System Simulator

**Developed By:** Pushp Jangra

**Section:** D

**Course:** B.Tech – Computer Science and Engineering

**Domain:** Operating Systems

## Future Scope

- Graphical representation of scheduling algorithms.
- More CPU and disk scheduling algorithms.
- Advanced performance comparison.
- Improved input validation and reporting.

## License

This project is developed for academic and educational purposes.
