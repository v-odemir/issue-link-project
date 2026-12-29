def buble_sort(values):
    """Return a sorted copy of values using bubble sort."""
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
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
    # Initialize distances to infinity, except the start node at 0
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue stores tuples of (current_distance, node)
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # Skip if we've already found a shorter path to this node
        if current_distance > distances[current_node]:
            continue
            
        # Check all neighboring nodes
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # If a shorter path to the neighbor is found, update and push to queue
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances

# Example Usage:
sample_graph = {
    'A': {'B': 2, 'C': 1},
    'B': {'A': 2, 'D': 3},
    'C': {'A': 1, 'D': 1},
    'D': {'B': 3, 'C': 1}
}

print(dijkstra(sample_graph, 'A'))
# Output: {'A': 0, 'B': 2, 'C': 1, 'D': 2}