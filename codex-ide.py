from typing import TypeVar

T = TypeVar("T")


def bubble_sort(items: list[T]) -> list[T]:
    """Return a new list sorted in ascending order using Bubble Sort."""
    result = items.copy()

    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result


def quick_sort(items: list[T]) -> list[T]:
    """Return a new list sorted in ascending order using Quick Sort."""
    if len(items) <= 1:
        return items.copy()

    pivot = items[len(items) // 2]
    less = [item for item in items if item < pivot]
    equal = [item for item in items if item == pivot]
    greater = [item for item in items if item > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def merge_sort(items: list[T]) -> list[T]:
    """Return a new list sorted in ascending order using Merge Sort."""
    if len(items) <= 1:
        return items.copy()

    midpoint = len(items) // 2
    left = merge_sort(items[:midpoint])
    right = merge_sort(items[midpoint:])
    merged: list[T] = []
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


if __name__ == "__main__":
    sample = [38, 27, 43, 3, 9, 82, 10]
    print("Original:", sample)
    print("Bubble Sort:", bubble_sort(sample))
    print("Quick Sort:", quick_sort(sample))
    print("Merge Sort:", merge_sort(sample))
