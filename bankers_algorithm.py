def bankers_algorithm():
    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resources: "))

    print("\nEnter Allocation Matrix (row by row, space-separated):")
    allocation = [list(map(int, input(f"P{i}: ").split())) for i in range(n)]

    print("\nEnter Maximum Matrix (row by row, space-separated):")
    maximum = [list(map(int, input(f"P{i}: ").split())) for i in range(n)]

    avail = list(
        map(int, input("\nEnter Available Resources (space-separated): ").split())
    )

    # Calculate Need Matrix: Need[i][j] = Max[i][j] - Allocation[i][j]
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    print("\nNeed Matrix:")
    for i in range(n):
        print(f"P{i}: {need[i]}")

    finish = [False] * n
    safe_seq = []
    work = avail[:]

    while len(safe_seq) < n:
        allocated_in_round = False
        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += allocation[i][j]
                    finish[i] = True
                    safe_seq.append(f"P{i}")
                    allocated_in_round = True

        if not allocated_in_round:
            break

    print()
    if len(safe_seq) == n:
        print("System is in a Safe State.")
        print("Safe Sequence:", " → ".join(safe_seq))
    else:
        print("System is in an Unsafe State.")


if __name__ == "__main__":
    bankers_algorithm()
