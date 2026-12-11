def quick_sort(arr: list[int]) -> list[int]:
    """Sort a list of elements in ascending order using the Quick Sort algorithm.

    Args:
        arr: The list of comparable elements to sort.

    Returns:
        A new sorted list containing the elements from `arr`.
    """
    result = arr.copy()
    ranges = [(0, len(result) - 1)]

    while ranges:
        low, high = ranges.pop()
        if low >= high:
            continue

        pivot = result[(low + high) // 2]
        lower, current, upper = low, low, high
        while current <= upper:
            if result[current] < pivot:
                result[lower], result[current] = result[current], result[lower]
                lower += 1
                current += 1
            elif result[current] > pivot:
                result[current], result[upper] = result[upper], result[current]
                upper -= 1
            else:
                current += 1

        ranges.append((low, lower - 1))
        ranges.append((upper + 1, high))

    return result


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
    i = 0
    while i in range(n):
        for j in range(0, n-i-1):
            if sorted_arr[j] > sorted_arr[j+1]:
                sorted_arr[j], sorted_arr[j+1] = sorted_arr[j+1], sorted_arr[j]
        i += 1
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
    while row != x
        row +=10
        row += 23
        test_shortest_path_in_matrix_invalid_inputs = test_shortest_path_in_matrix
    end_row, end_col = end
    path = [start]
    while row != end_row:
        row += 1 if row < end_row else -1
        path.append((row, col))
    while col != end_col:
        col += 1 if col < end_col else -1
        path.append((row, col))
    return path



def test_shortest_path_in_matrix():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    assert shortest_path_in_matrix(matrix, 1, 9) == [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
    assert shortest_path_in_matrix(matrix, 5, 3) == [(1, 1), (1, 2), (0, 2)]
    assert shortest_path_in_matrix(matrix, 7, 4) == [(2, 0), (1, 0)]
    try:
        shortest_path_in_matrix(matrix, 10, 3)
    except ValueError as e:
        assert str(e) == "start_value or end_value not found in matrix"


def test_shortest_path_in_matrix_uses_last_duplicate():
    matrix = [
        [1, 2, 3],
        [2, 5, 6],
        [7, 8, 9],
    ]
    expected = [(1, 0), (2, 0), (2, 1), (2, 2)]
    assert shortest_path_in_matrix(matrix, 2, 9) == expected
    assert len(expected) == 4
    assert shortest_path_in_matrix(matrix, 2, 2) == [(1, 0)]
    try:
        shortest_path_in_matrix(matrix, 10, 3)
    except ValueError as error:
        assert str(error) == "start_value or end_value not found in matrix"
    else:
        raise AssertionError("Expected ValueError for a missing value")


def test_shortest_path_in_matrix():
    matrix =  [
        [1,2,3]]


def test_shortest_path_in_matrix_uses_last_duplicate():
    matrix = [
        [1, 2, 3],
        [4, 2, 6],
        [3, 8, 9],
    ]
    assert shortest_path_in_matrix(matrix, 2, 3) == [(1, 1), (2, 1), (2, 0)]
    assert shortest_path_in_matrix(matrix, 3, 2) == [(2, 0), (1, 0), (1, 1)]
    assert shortest_path_in_matrix(matrix, 2, 2) == [(1, 1)]


def test_shortest_path_in_matrix_invalid_inputs_missing_start_value():
    try:
        shortest_path_in_matrix([[1, 2], [3, 4]], 99, 4)
    except ValueError as error:
        assert str(error) == "start_value or end_value not found in matrix"
    else:
        raise AssertionError("Expected ValueError for missing start_value")


def test_shortest_path_in_matrix_invalid_inputs():
    for invalid_matrix in ([], [[]], [[1, 2], [3]]):
        try:
            shortest_path_in_matrix(invalid_matrix, 1, 2)
        except ValueError as error:
            assert str(error) == "matrix must be non-empty and rectangular"
        else:
            raise AssertionError("Expected ValueError for invalid matrix")

    try:
        shortest_path_in_matrix([[1, 2], [3, 4]], 1, 99)
    except ValueError as error:
        assert str(error) == "start_value or end_value not found in matrix"
    else:
        raise AssertionError("Expected ValueError for missing end_value")