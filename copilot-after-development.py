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
	n = len(result)
	for end in range(n - 1, 0, -1):
		swapped = False
		for index in range(end):
			if result[index] > result[index + 1]:
				result[index], result[index + 1] = result[index + 1], result[index]
				swapped = True
		if not swapped:
			break
	return result

def heap_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using heap sort."""
	result = list(values)
	n = len(result)
	start = (n - 2) // 2
	while start >= 0:
		_heapify(result, start, n - 1)
		start -= 1
	end = n - 1
	while end > 0:
		result[end], result[0] = result[0], result[end]
		_heapify(result, 0, end - 1)
		end -= 1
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
	for row in range(1, height + 1):
		spaces = " " * (height - row)
		stars = "*" * (2 * row - 1)
		print(spaces + stars)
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

def shortest_path_in_matrix(matrix: list, start_value, end_value) -> list:
	"""Return the shortest path (list of (row, col) coordinates) between the
	cells containing start_value and end_value in the given matrix, using
	BFS over 4-directional (up, down, left, right) neighbors.

	Raises ValueError if either value is not found in the matrix or if
	no path exists between them.
	"""
	start = None
	end = None
	row_index = 0
	while row_index < len(matrix):
		row = matrix[row_index]
		col_index = 0
		while col_index < len(row):
			cell = row[col_index]
			if cell == start_value:
				start = (row_index, col_index)
			if cell == end_value:
				end = (row_index, col_index)
			col_index += 1
		row_index += 1

	if start is None or end is None:
		raise ValueError("start_value or end_value not found in matrix")

	if start == end:
		return [start]

	rows = len(matrix)
	cols = len(matrix[0]) if rows > 0 else 0

	visited = {start}
	queue = [start]
	previous = {}

	while queue:
		next_queue = []
		current_index = 0
		while current_index < len(queue):
			current = queue[current_index]
			current_row, current_col = current
			neighbors = (
				(current_row - 1, current_col),
				(current_row + 1, current_col),
				(current_row, current_col - 1),
				(current_row, current_col + 1),
			)
			neighbor_index = 0
			while neighbor_index < len(neighbors):
				neighbor = neighbors[neighbor_index]
				neighbor_row, neighbor_col = neighbor
				if not (0 <= neighbor_row < rows and 0 <= neighbor_col < cols):
					neighbor_index += 1
					continue
				if neighbor in visited:
					neighbor_index += 1
					continue
				visited.add(neighbor)
				previous[neighbor] = current
				if neighbor == end:
					path = [end]
					while path[-1] != start:
						path.append(previous[path[-1]])
					path.reverse()
					return path
				next_queue.append(neighbor)
				neighbor_index += 1
			current_index += 1
		queue = next_queue

	raise ValueError("no path exists between start_value and end_value")

def insertion_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using insertion sort."""
	result = list(values)
	index = 1
	while index < len(result):
		value = result[index]
		position = index - 1
		while position >= 0 and result[position] > value:
			result[position + 1] = result[position]
			position -= 1
		result[position + 1] = value
		index += 1
	return result


def quick_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using quick sort."""
	if len(values) <= 1:
		return list(values)
	pivot = values[len(values) // 2]
	less = [item for item in values if item < pivot]
	equal = [item for item in values if item == pivot]
	greater = [item for item in values if item > pivot]
	return quick_sort(less) + equal + quick_sort(greater)


def shell_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using shell sort."""
	result = list(values)
	gap = len(result) // 2
	while gap > 0:
		index = gap
		while index < len(result):
			value = result[index]
			position = index
			while position >= gap and result[position - gap] > value:
				result[position] = result[position - gap]
				position -= gap
			result[position] = value
			index += 1
		gap //= 2
	return result
