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


def shortest_path_in_matrix(matrix: list[list[int]], start_value: int, end_value: int) -> list[tuple[int, int]]:
    """Return a shortest four-directional path as (row, column) coordinates.

    All cells are traversable. If a value occurs more than once, its last
    occurrence in row-major order is used. Both endpoints are included.
    Raises ValueError for an empty or non-rectangular matrix or missing values.
    """
    if not matrix or not matrix[0] or any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("matrix must be non-empty and rectangular")

    start = None
    end = None
    for row_index, row in enumerate(matrix):
        for col_index, value in enumerate(row):
            if value == start_value:
                start = (row_index, col_index)
            if value == end_value:
                end = (row_index, col_index)

    if start is None or end is None:
        raise ValueError("start_value or end_value not found in matrix")

    row, col = start
    end_row, end_col = end
    path = [start]
    while row != end_row:
        row += 1 if row < end_row else -1
        path.append((row, col))
    while col != end_col:
        col += 1 if col < end_col else -1
        path.append((row, col))
    return path
