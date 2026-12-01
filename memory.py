
def fifo():
    pages = list(map(int, input("Enter page reference string (space separated): ").split()))
    capacity = int(input("Enter number of frames: "))

    frames = []
    page_faults = 0

    print("\nPage\tFrames\t\tStatus")

    for page in pages:
        if page not in frames:
            page_faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                frames.pop(0)
                frames.append(page)

            status = "Page Fault"
        else:
            status = "Hit"

        print(f"{page}\t{frames}\t{status}")

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", len(pages) - page_faults)

def lru():
    pages = list(map(int, input("Enter page reference string (space separated): ").split()))
    capacity = int(input("Enter number of frames: "))

    frames = []
    recent = []
    page_faults = 0

    print("\nPage\tFrames\t\tStatus")

    for page in pages:
        if page in frames:
            recent.remove(page)
            recent.append(page)
            status = "Hit"

        else:
            page_faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                old_page = recent.pop(0)
                frames.remove(old_page)
                frames.append(page)

            recent.append(page)
            status = "Page Fault"

        print(f"{page}\t{frames}\t{status}")

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", len(pages) - page_faults)
