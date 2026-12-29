def bubble_sort(items):
    """Return a new list containing the items sorted in ascending order."""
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
