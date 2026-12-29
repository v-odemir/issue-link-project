def bubble_sort(items):
    """Return a sorted copy of items using bubble sort."""
    result = list(items)

    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result

def selection_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using selection sort."""
	result = list(values)

	index = 0
	while index < len(result) - 1:
		minimum = index
		candidate = index + 1
		while candidate < len(result):
			if result[candidate] < result[minimum]:
				minimum = candidate
			candidate += 1
		if minimum != index:
			result[index], result[minimum] = result[minimum], result[index]
		index += 1

	return result

def merge_sort(items):
    """Return a sorted copy of items using merge sort."""
    if len(items) <= 1:
        return list(items)

    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])

    result = []
    left_index = right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
