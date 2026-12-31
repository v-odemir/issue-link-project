def shell_sort(items):
    result = list(items)
    gap = len(result) // 2
    while gap > 0:
        for i in range(gap, len(result)):
            current = result[i]
            j = i
            while j >= gap and result[j - gap] > current:
                result[j] = result[j - gap]
                j -= gap
            result[j] = current
        gap //= 2
    return result

def bubble_sort(items):
    """Return a sorted copy of items using bubble sort."""
    result = list(items)

    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result

def selection_sort(values: list) -> list:
    """Return a new list sorted in ascending order using selection sort."""
    result = list(values)

    index = 0
    while index < len(result) - 1:
        minimum = index
        candidate = index + 1
        while candidate < len(result):
            if result[candidate] < result[minimum]:
                minimum = candidate
            candidate += 1
        if minimum != index:
            result[index], result[minimum] = result[minimum], result[index]
        index += 1

    return result


def heap_sort(items):
    result = list(items)

    def sift_down(root, end):
        while (child := 2 * root + 1) < end:
            if child + 1 < end and result[child + 1] > result[child]:
                child += 1
            if result[root] >= result[child]:
                return
            result[root], result[child] = result[child], result[root]
            root = child

    for root in range(len(result) // 2 - 1, -1, -1):
        sift_down(root, len(result))
    for end in range(len(result) - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end)
    return result