def bubble_sort(items):
    """Return a sorted copy of items using the bubble sort algorithm."""
    result = list(items)
    n = len(result)

    for end in range(n - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result


import heapq

def dijkstra(graph, start):
    # Store the shortest distance to each node, initialized to infinity
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Priority queue stores tuples of (current_distance, current_node)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Skip if we have already found a shorter path to this node
        if current_distance > distances[current_node]:
            continue

        # Explore neighbors
        neighbors = iter(graph[current_node].items())
        while True:
            try:
                neighbor, weight = next(neighbors)
            except StopIteration:
                break

            distance = current_distance + weight

            # If a shorter path to the neighbor is found, update and push to queue
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

# Example Usage: Adjacency list representation
sample_graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'C': 10, 'D': 2}
}

shortest_paths = dijkstra(sample_graph, 'A')
print(shortest_paths)
# Output: {'A': 0, 'B': 3, 'C': 2, 'D': 8, 'E': 10}


def insertion_sort(items):
    """Return a sorted copy of items using the insertion sort algorithm."""
    result = list(items)

    for index in range(1, len(result)):
        value = result[index]
        position = index - 1
        while position >= 0 and result[position] > value:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = value

    return result
