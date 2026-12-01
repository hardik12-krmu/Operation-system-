

def fcfs():
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        at = int(input(f"Arrival time of P{i+1}: "))
        bt = int(input(f"Burst time of P{i+1}: "))
        processes.append([i+1, at, bt])

    processes.sort(key=lambda x: x[1])

    current_time = 0
    total_wt = 0
    total_tat = 0

    print("\nProcess\tWaiting Time\tTurnaround Time")

    for p in processes:
        pid, at, bt = p
        current_time = max(current_time, at)

        wt = current_time - at
        current_time += bt
        tat = current_time - at

        total_wt += wt
        total_tat += tat

        print(f"P{pid}\t{wt}\t\t{tat}")

    print("\nAverage Waiting Time:", round(total_wt / n, 2))
    print("Average Turnaround Time:", round(total_tat / n, 2))


def sjf():
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        at = int(input(f"Arrival time of P{i+1}: "))
        bt = int(input(f"Burst time of P{i+1}: "))
        processes.append([i+1, at, bt])

    completed = []
    current_time = 0
    total_wt = 0
    total_tat = 0

    print("\nProcess\tWaiting Time\tTurnaround Time")

    while len(completed) < n:
        ready = [p for p in processes
                 if p[1] <= current_time and p not in completed]

        if not ready:
            current_time += 1
            continue

        p = min(ready, key=lambda x: x[2])
        pid, at, bt = p

        wt = current_time - at
        current_time += bt
        tat = current_time - at

        total_wt += wt
        total_tat += tat
        completed.append(p)

        print(f"P{pid}\t{wt}\t\t{tat}")

    print("\nAverage Waiting Time:", round(total_wt / n, 2))
    print("Average Turnaround Time:", round(total_tat / n, 2))


def round_robin():
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        at = int(input(f"Arrival time of P{i+1}: "))
        bt = int(input(f"Burst time of P{i+1}: "))
        processes.append([i+1, at, bt, bt])

    quantum = int(input("Enter time quantum: "))

    remaining = [p[3] for p in processes]
    current_time = 0
    completed = 0
    total_wt = 0
    total_tat = 0
    queue = []
    added = set()

    while completed < n:
        for i, p in enumerate(processes):
            if p[1] <= current_time and i not in added:
                queue.append(i)
                added.add(i)

        if not queue:
            current_time += 1
            continue

        i = queue.pop(0)
        execute = min(quantum, remaining[i])
        current_time += execute
        remaining[i] -= execute

        for j, p in enumerate(processes):
            if p[1] <= current_time and j not in added:
                queue.append(j)
                added.add(j)

        if remaining[i] > 0:
            queue.append(i)
        else:
            completed += 1
            at = processes[i][1]
            bt = processes[i][3]
            tat = current_time - at
            wt = tat - bt
            total_wt += wt
            total_tat += tat

            print(f"P{processes[i][0]}  Waiting: {wt}  Turnaround: {tat}")

    print("Average Waiting Time:", round(total_wt / n, 2))
    print("Average Turnaround Time:", round(total_tat / n, 2))
