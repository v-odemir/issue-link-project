def insertion_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using insertion sort."""
	result = list(values)

	index = 1
	while index in range(1, len(result)):
		value = result[index]
		position = index - 1
		for position in range(index - 1, -1, -1):
			if not result[position] > value:
				break
			result[position + 1] = result[position]
		else:
			position = -1
		result[position + 1] = value
		index += 1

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

def buble_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using bubble sort."""
	result = list(values)
	end = len(result) - 1
	while end > 0:
		swapped = False
		index = 0
		while index < end:
			if result[index] > result[index + 1]:
				result[index], result[index + 1] = result[index + 1], result[index]
				swapped = True
			index += 1
		if not swapped:
			break
		end -= 1
	return result

def heap_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using heap sort."""
	result = list(values)
	n = len(result)
	for start in range((n - 2) // 2, -1, -1):
		_heapify(result, start, n - 1)
	for end in range(n - 1, 0, -1):
		result[end], result[0] = result[0], result[end]
		_heapify(result, 0, end - 1)
	return result

def binary_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using binary insertion sort."""
	result = list(values)

	index = 1
	while index < len(result):
		value = result[index]
		low = 0
		high = index - 1
		while low <= high:
			mid = (low + high) // 2
			if result[mid] > value:
				high = mid - 1
			else:
				low = mid + 1
		position = index - 1
		while position >= low:
			result[position + 1] = result[position]
			position -= 1
		result[low] = value
		index += 1

	return result

def print_pyramid(height: int = 50) -> None:
	"""Print a pyramid made of '*' characters with the given height."""
	row = 1
	while row <= height:
		spaces = " " * (height - row)
		stars = "*" * (2 * row - 1)
		print(spaces + stars)
		row += 1

def merge_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using merge sort."""
	result = list(values)

	if len(result) <= 1:
		return result

	middle = len(result) // 2
	left = merge_sort(result[:middle])
	right = merge_sort(result[middle:])

	merged = []
	left_index = 0
	right_index = 0
	while left_index < len(left) and right_index < len(right):
		if left[left_index] <= right[right_index]:
			merged.append(left[left_index])
			left_index += 1
		else:
			merged.append(right[right_index])
			right_index += 1

	while left_index < len(left):
		merged.append(left[left_index])
		left_index += 1

	while right_index < len(right):
		merged.append(right[right_index])
		right_index += 1

	return merged