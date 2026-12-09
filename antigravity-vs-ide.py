def quick_sort(arr: list[int]) -> list[int]:
    """Sort a list of elements in ascending order using the Quick Sort algorithm.

    Args:
        arr: The list of comparable elements to sort.

    Returns:
        A new sorted list containing the elements from `arr`.
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    sample = [34, 7, 23, 32, 5, 62, 12, 5]
    print("Original:", sample)
    print("Sorted:", quick_sort(sample))
