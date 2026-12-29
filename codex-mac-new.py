from heapq import heappop, heappush
from itertools import count


def dijkstra(graph, start):
    """Başlangıç düğümünden erişilebilir düğümlere en kısa mesafeleri hesaplar."""
    for neighbors in graph.values():
        if any(weight < 0 for weight in neighbors.values()):
            raise ValueError("Kenar ağırlıkları negatif olamaz.")

    distances = {start: 0}
    sequence = count()
    queue = [(0, next(sequence), start)]

    while queue:
        distance, _, node = heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, {}).items():
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                heappush(queue, (candidate, next(sequence), neighbor))

    return distances


if __name__ == "__main__":
    graph = {
        "A": {"B": 4, "C": 1},
        "B": {"D": 1},
        "C": {"B": 2, "D": 5},
        "D": {},
    }
    print(dijkstra(graph, "A"))
    
    
def merge_sort(values):
    """Değerleri merge sort ile sıralayıp yeni bir liste döndürür."""
    values = list(values)
    if len(values) <= 1:
        return values

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]    
