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


def buble_sort(arr: list[int]) -> list[int]:
    """Sort a list of elements in ascending order using the Bubble Sort algorithm.
    Args:
        arr: The list of comparable elements to sort.
    Returns:
        A new sorted list containing the elements from `arr`.
    """
    n = len(arr)
    sorted_arr = arr.copy()
    for i in range(n):
        for j in range(0, n-i-1):
            if sorted_arr[j] > sorted_arr[j+1]:
                sorted_arr[j], sorted_arr[j+1] = sorted_arr[j+1], sorted_arr[j]
    return sorted_arr

def _test_sort(test)
    lkgjlksdfjgldkfjg
    dsflgkjdlfgkjdfg
    sdfglkdsflgksdfg
    sdfglsdlfgksdflgdfg

def _test_added_sort(x) -> x:
    fdsfdsfgdfglgkdfl
    dfgkgdfgwe5bgfh
    5rtdfgewgrkgjdhfkgjdhfg
    dfgrgdsgtfg2dkjfghdkfjghdkjfg
    4gdfgsfgdfg