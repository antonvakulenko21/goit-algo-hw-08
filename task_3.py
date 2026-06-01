import heapq


def min_connection_cost(cables):
    """Find minimum total cost to connect cables."""
    if len(cables) <= 1:
        return 0

    heap = cables.copy()
    heapq.heapify(heap)
    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)
        print(f"Connect {first} + {second} = {cost}")

    return total_cost


def main():
    cables = [4, 3, 2, 6]
    print("Cables:", cables)
    print("Minimum total cost:", min_connection_cost(cables))


if __name__ == "__main__":
    main()
