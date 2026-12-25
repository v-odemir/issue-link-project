def buble_sort(items: list[int]) -> list[int]:
    """Return a copy of items sorted in ascending order with Bubble Sort."""
    result = items.copy()

    for end in range(len(result) - 1, 0, -1):
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]

    return result
