
def bankers():
    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resource types: "))

    print("\nEnter Allocation Matrix:")
    allocation = []

    for i in range(n):
        row = list(map(int, input(f"P{i}: ").split()))
        allocation.append(row)

    print("\nEnter Maximum Matrix:")
    maximum = []

    for i in range(n):
        row = list(map(int, input(f"P{i}: ").split()))
        maximum.append(row)

    available = list(map(int, input("\nEnter Available Resources: ").split()))

    need = []
    for i in range(n):
        need.append([
            maximum[i][j] - allocation[i][j]
            for j in range(m)
        ])

    finish = [False] * n
    safe_sequence = []
    work = available.copy()

    while len(safe_sequence) < n:
        found = False

        for i in range(n):
            if not finish[i] and all(
                need[i][j] <= work[j] for j in range(m)
            ):
                for j in range(m):
                    work[j] += allocation[i][j]

                safe_sequence.append(i)
                finish[i] = True
                found = True

        if not found:
            print("\nSystem is NOT in a safe state.")
            return

    print("\nSystem is in a SAFE state.")
    print("Safe Sequence:", " -> ".join(
        f"P{i}" for i in safe_sequence
    ))
