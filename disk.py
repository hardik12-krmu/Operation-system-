
def disk_fcfs():
    head = int(input("Enter initial head position: "))
    requests = list(map(int, input("Enter disk requests: ").split()))

    current = head
    total_seek = 0

    print("\nDisk Head Movement:")

    for request in requests:
        movement = abs(current - request)
        total_seek += movement
        print(f"{current} -> {request}  Movement: {movement}")
        current = request

    print("\nTotal Head Movement:", total_seek)


def sstf():
    head = int(input("Enter initial head position: "))
    requests = list(map(int, input("Enter disk requests: ").split()))

    current = head
    total_seek = 0
    order = []

    while requests:
        nearest = min(requests, key=lambda x: abs(x - current))

        movement = abs(current - nearest)
        total_seek += movement

        order.append(nearest)
        current = nearest
        requests.remove(nearest)

    print("\nSSTF Disk Order:", order)
    print("Total Head Movement:", total_seek)
