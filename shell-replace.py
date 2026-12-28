def bubble_sort(values):
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        i = 0
        while i < end:
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
            i += 1
        if not swapped:
            break
    return result
