def insertion_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using insertion sort."""
	result = list(values)

	for index in range(1, len(result)):
		value = result[index]
		position = index - 1
		for position in range(index - 1, -1, -1):
			if not result[position] > value:
				break
			result[position + 1] = result[position]
		else:
			position = -1
		result[position + 1] = value

	return result
