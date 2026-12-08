def insertion_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using insertion sort."""
	result = list(values)

	for index in range(1, len(result)):
		value = result[index]
		position = index - 1
		while position >= 0 and result[position] > value:
			result[position + 1] = result[position]
			position -= 1
		result[position + 1] = value

	return result
