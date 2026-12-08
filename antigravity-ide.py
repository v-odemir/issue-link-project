from typing import TypeVar

T = TypeVar("T")


def merge_sort(items: list[T]) -> list[T]:
    """Return a new list sorted in ascending order using Merge Sort."""
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[T], right: list[T]) -> list[T]:
    """Merge two sorted lists into a single sorted list."""
    result: list[T] = []
    i = j = 0

    while i < len(left) and j < len(right):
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
    """Return a new list sorted in ascending order using Quick Sort."""
    if len(items) <= 1:
        return items.copy()

    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]

    return quick_sort(less) + equal + quick_sort(greater)


if __name__ == "__main__":
    sample = [38, 27, 43, 3, 9, 82, 10]
    assert merge_sort(sample) == sorted(sample)
    assert quick_sort(sample) == sorted(sample)
    assert merge_sort([]) == []
    assert quick_sort([1]) == [1]
    assert merge_sort([1, 2, 3]) == sorted([1, 2, 3])
    assert quick_sort([1, 2, 3]) == sorted([1, 2, 3])
    assert merge_sort([1, 1, 1, 1, 1]) == sorted([1, 1, 1, 1, 1])
    assert quick_sort([1, 1, 1, 1, 1]) == sorted([1, 1, 1, 1, 1])
    print("Original:", sample)
    print("Merge Sort:", merge_sort(sample))
    print("Quick Sort:", quick_sort(sample))
    print("All tests passed!")
    print(merge_sort([5, 2, 8, 1, 9]))
    print(quick_sort([5, 2, 8, 1, 9]))


if __name__ == "__main__":
    sample = [38, 27, 43, 3, 9, 82, 10]
    print("Original:", sample)
    print("Merge Sort:", merge_sort(sample))
    print("Quick Sort:", quick_sort(sample))