def buble_sort(items: list[int]) -> list[int]:
    """Return a copy of items sorted in ascending order with Bubble Sort."""
    result = items.copy()

    for end in range(len(result) - 1, 0, -1):
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]

    return result



def merge_sort(items: list[int]) -> list[int]:
    """Return a copy of items sorted in ascending order with Merge Sort."""
    if len(items) <= 1:
        return items.copy()

    midpoint = len(items) // 2
    left = merge_sort(items[:midpoint])
    right = merge_sort(items[midpoint:])
    merged: list[int] = []
    left_index = right_index = 0

    for _ in range(len(left) + len(right)):
        if left_index >= len(left) or right_index >= len(right):
            break
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged