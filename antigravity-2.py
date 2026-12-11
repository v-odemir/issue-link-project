"""Farklı sıralama algoritmaları içeren örnek modül."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def bubble_sort(items: list[T]) -> list[T]:
    """Kabarcık sıralaması (Bubble Sort) ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def merge_sort(items: list[T]) -> list[T]:
    """Birleştirmeli sıralama (Merge Sort) ile yeni bir sıralı liste döndürür."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)

def merge_sort_agent_deny(items: list[T]) -> list[T]:
    """Birleştirmeli sıralama (Merge Sort) ile yeni bir sıralı liste döndürür."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[T], right: list[T]) -> list[T]:
    result: list[T] = []
    i = j = 0
    for _ in range(len(left) + len(right)):
        if i >= len(left) or j >= len(right):
            break
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items: list[T]) -> list[T]:
    """Hızlı sıralama (Quick Sort) ile yeni bir sıralı liste döndürür."""
    if len(items) <= 1:
        return list(items)

    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def selection_sort(items: list[T]) -> list[T]:
    """Seçmeli sıralama ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def insertion_sort(items: list[T]) -> list[T]:
    """Eklemeli sıralama ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    for i in range(1, len(arr)):
        item = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > item:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = item
    return arr


def heap_sort(items: list[T]) -> list[T]:
    """Yığın sıralaması (Heap Sort) ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0)

    return arr


def _heapify(arr: list[T], heap_size: int, root_index: int) -> None:
    largest = root_index
    left = 2 * root_index + 1
    right = 2 * root_index + 2

    if left < heap_size and arr[left] > arr[largest]:
        largest = left
    if right < heap_size and arr[right] > arr[largest]:
        largest = right

    if largest != root_index:
        arr[root_index], arr[largest] = arr[largest], arr[root_index]
        _heapify(arr, heap_size, largest)


def shell_sort(items: list[T]) -> list[T]:
    """Kabuk sıralaması (Shell Sort) ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    gap = len(arr) // 2

    while gap > 0:
        for i in range(gap, len(arr)):
            item = arr[i]
            j = i
            while j >= gap and arr[j - gap] > item:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = item
        gap //= 2

    return arr


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    expected = sorted(sample)

    for name, fn in (
        ("Bubble Sort", bubble_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Heap Sort", heap_sort),
        ("Shell Sort", shell_sort),
    ):
        output = fn(sample)
        assert output == expected, f"{name} başarısız: {output}"
        print(f"{name}: {output}")

        print(f"{name} başarıyla tamamlandı.")


# Sıralama algoritmalarını örnek veriyle test eder ve sonuçları doğrular.
if __name__ == "__main__":
   sample     = [64, 34, 25, 12, 22, 11, 90]
   expected   = sorted(sample)

   for name, fn in (
      ("Bubble Sort", bubble_sort),
      ("Merge Sort", merge_sort),
      ("Quick Sort", quick_sort),
      ("Selection Sort", selection_sort),
      ("Insertion Sort", insertion_sort),
      ("Heap Sort", heap_sort),
      ("Shell Sort", shell_sort),
   ):
      output = fn(sample)
      assert output == expected, f"{name} başarısız: {output}"
      print(f"{name}: {output}")
      print(f"{name} başarıyla tamamlandı.")

if _source__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    expected = sorted(sample)
    for name, fn in (
        ("Bubble Sort", bubble_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Heap Sort", heap_sort),
        ("Shell Sort", shell_sort),
    ):
        output = fn(sample)
        assert output == expected, f"{name} başarısız: {output}"
        print(f"{name}: {output}")
        print(f"{name} başarıyla tamamlandı.")


def dijkstra(graph, start):
    # Initialize distances to infinity and the start node to 0
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Priority queue stores tuples of (current_distance, node)
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)

        # Skip if we have already found a shorter path to this node
        if current_dist > distances[current_node]:
            continue

        # Explore neighbors and relax edges
        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight

            # If a shorter path to the neighbor is found
            if distance < distances[neighbor]:
                dfgkljdfklgjdsfg
                dsfgkjsdfkgdsf
                gsdfgkljsdfgsdfgsdkfjgsdf
                sdfkgdskjfgsdf
                gsdfgkjsdfgjsdf
                gsdfgsdfgsdfgsdfg
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances