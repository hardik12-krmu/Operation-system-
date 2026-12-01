
def fifo_faults(pages, capacity):
    frames = []
    faults = 0

    for page in pages:
        if page not in frames:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                frames.pop(0)
                frames.append(page)

    return faults


def lru_faults(pages, capacity):
    frames = []
    recent = []
    faults = 0

    for page in pages:
        if page in frames:
            recent.remove(page)
            recent.append(page)
        else:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                old = recent.pop(0)
                frames.remove(old)
                frames.append(page)

            recent.append(page)

    return faults


def disk_fcfs(head, requests):
    return sum(
        abs(requests[i] - (head if i == 0 else requests[i - 1]))
        for i in range(len(requests))
    )


def disk_sstf(head, requests):
    requests = requests.copy()
    total = 0
    current = head

    while requests:
        nearest = min(requests, key=lambda x: abs(x - current))
        total += abs(nearest - current)
        current = nearest
        requests.remove(nearest)

    return total


def performance_analysis():
    pages = [1, 2, 3, 1, 4, 2, 5]
    capacity = 3

    head = 50
    requests = [82, 170, 43, 140, 24, 16, 190]

    print("\n================================")
    print("       OSim Performance Analysis")
    print("================================")

    fifo = fifo_faults(pages, capacity)
    lru = lru_faults(pages, capacity)

    print("\nMEMORY PERFORMANCE")
    print("FIFO Page Faults:", fifo)
    print("LRU Page Faults:", lru)

    if fifo < lru:
        print("Better Algorithm: FIFO")
    elif lru < fifo:
        print("Better Algorithm: LRU")
    else:
        print("Both algorithms have equal page faults.")

    fcfs = disk_fcfs(head, requests)
    sstf = disk_sstf(head, requests)

    print("\nDISK PERFORMANCE")
    print("FCFS Head Movement:", fcfs)
    print("SSTF Head Movement:", sstf)

    if fcfs < sstf:
        print("Better Algorithm: FCFS")
    elif sstf < fcfs:
        print("Better Algorithm: SSTF")
    else:
        print("Both algorithms have equal head movement.")

    print("\nAnalysis Completed!")
