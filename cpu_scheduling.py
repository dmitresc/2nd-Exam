from collections import deque


def simulate_fcfs(processes):
    # Sort by Arrival Time, then Process ID
    procs = sorted(processes, key=lambda x: (x["at"], x["pid"]))
    current_time = 0
    gantt = []
    total_tat = 0
    total_wt = 0

    for p in procs:
        if current_time < p["at"]:
            gantt.append(("IDLE", current_time, p["at"]))
            current_time = p["at"]

        start_time = current_time
        current_time += p["bt"]
        gantt.append((f"P{p['pid']}", start_time, current_time))

        tat = current_time - p["at"]
        wt = tat - p["bt"]
        total_tat += tat
        total_wt += wt

    print_results(
        "First Come First Serve (FCFS)",
        gantt,
        total_wt / len(procs),
        total_tat / len(procs),
    )


def simulate_rr(processes, quantum):
    procs = sorted(processes, key=lambda x: (x["at"], x["pid"]))
    n = len(procs)
    rem_bt = {p["pid"]: p["bt"] for p in procs}
    at_map = {p["pid"]: p["at"] for p in procs}
    bt_map = {p["pid"]: p["bt"] for p in procs}

    current_time = 0
    completed = 0
    idx = 0
    queue = deque()
    gantt = []
    total_tat = 0
    total_wt = 0

    # Push initial processes arriving at time 0
    while idx < n and procs[idx]["at"] <= current_time:
        queue.append(procs[idx]["pid"])
        idx += 1

    while completed < n:
        if not queue:
            next_arrival = procs[idx]["at"]
            gantt.append(("IDLE", current_time, next_arrival))
            current_time = next_arrival
            while idx < n and procs[idx]["at"] <= current_time:
                queue.append(procs[idx]["pid"])
                idx += 1

        pid = queue.popleft()
        exec_time = min(quantum, rem_bt[pid])
        start_time = current_time
        current_time += exec_time
        rem_bt[pid] -= exec_time
        gantt.append((f"P{pid}", start_time, current_time))

        # Add newly arrived processes before re-queuing the current process
        while idx < n and procs[idx]["at"] <= current_time:
            queue.append(procs[idx]["pid"])
            idx += 1

        if rem_bt[pid] > 0:
            queue.append(pid)
        else:
            completed += 1
            tat = current_time - at_map[pid]
            wt = tat - bt_map[pid]
            total_tat += tat
            total_wt += wt

    print_results(
        f"Round Robin (Quantum = {quantum})",
        gantt,
        total_wt / n,
        total_tat / n,
    )


def print_results(title, gantt, avg_wt, avg_tat):
    print(f"\n--- {title} ---")
    print("Gantt Chart:")
    chart = " | ".join([f"{label} ({start}-{end})" for label, start, end in gantt])
    print(f"| {chart} |")
    print(f"Average Waiting Time:    {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")


def main():
    n = int(input("Enter number of processes: "))
    processes = []
    for i in range(1, n + 1):
        at = int(input(f"Enter Arrival Time for P{i}: "))
        bt = int(input(f"Enter Burst Time for P{i}: "))
        processes.append({"pid": i, "at": at, "bt": bt})

    quantum = int(input("Enter Time Quantum (for Round Robin): "))

    simulate_fcfs(processes)
    simulate_rr(processes, quantum)


if __name__ == "__main__":
    main()
4