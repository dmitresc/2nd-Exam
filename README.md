# 1. Create README.md
@"
# Operating Systems Lab Exam 2: CPU Scheduling & Banker's Algorithm

## Overview
This project implements fundamental Operating System algorithms in Python:
1. **CPU Scheduling:** First Come First Serve (FCFS) and Round Robin (RR) scheduling with Gantt charts and average waiting/turnaround time calculations.
2. **Deadlock Avoidance:** Banker's Algorithm to determine whether a system is in a safe or unsafe state and generate a valid safe sequence.

## Prerequisites
* **Python 3.x** installed on your system.
* No external libraries required.

## How to Run
1. Open your terminal or PowerShell in the project folder.
2. Run the Python script:
   ```bash
   python bankers_algorithm.py
   ```
3. Follow the on-screen prompts to enter the number of processes, resources, Allocation Matrix, Maximum Matrix, and Available Resources.
"@ | Out-File -FilePath "README.md" -Encoding utf8

# 2. Create sample_io.txt
@"
==================================================
PART 1: CPU SCHEDULING (FCFS & ROUND ROBIN)
==================================================

--- Sample Output ---
--- First Come First Serve (FCFS) ---
Gantt Chart:

| P1 (0-6) | P4 (6-11) | P3 (11-13) | P2 (13-22) | P5 (22-25) |
Average Waiting Time:    6.60
Average Turnaround Time: 11.60

--- Round Robin (Quantum = 8) ---
Gantt Chart:

| P1 (0-6) | P4 (6-11) | P3 (11-13) | P2 (13-21) | P5 (21-24) | P2 (24-25) |
Average Waiting Time:    7.00
Average Turnaround Time: 12.00


==================================================
PART 2: BANKER'S ALGORITHM (OUTPUT ONLY)
==================================================

Need Matrix:
P0: [4, 6, 8]
P1: [4, 9, 2]
P2: [0, 2, 2]
P3: [0, 0, 7]
P4: [3, 4, 5]

System is in a Safe State.
Safe Sequence: P1 -> P2 -> P3 -> P4 -> P0
"@ | Out-File -FilePath "sample_io.txt" -Encoding utf8

# 3. Initialize Git and push to your repository
git init
git add .
git commit -m "Add commented code, README, and sample output for Lab Exam 2"
git branch -M main
git remote add origin https://github.com
git push -u origin main
