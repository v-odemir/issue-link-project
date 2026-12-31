def bubble_sort(values):
    """Değerleri küçükten büyüğe sıralayıp yeni bir liste döndürür."""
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


if __name__ == "__main__":
    print(bubble_sort([5, 1, 4, 2, 8]))
