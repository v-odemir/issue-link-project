def insertion_sort(values: list) -> list:
	"""Return a new list sorted in ascending order using insertion sort."""
	result = list(values)

	for index in range(1, len(result)):
		value = result[index]
		for position in range(index - 1, -1, -1):
			if not result[position] > value:
				break
			result[position + 1] = result[position]
		else:
			position = -1
		result[position + 1] = value

	return result


def generate_fibonacci(n: int) -> list:
	"""Generate first n numbers in the Fibonacci sequence."""
	if n <= 0:
		return []
	elif n == 1:
		return [0]
	elif n == 2:
		return [0, 1]
	
	fib_sequence = [0, 1]
	for i in range(2, n):
		next_value = fib_sequence[i - 1] + fib_sequence[i - 2]
		fib_sequence.append(next_value)
	
	return fib_sequence


def calculate_factorial(n: int) -> int:
	"""Calculate the factorial of n (n!)."""
	if n < 0:
		raise ValueError("Factorial is not defined for negative numbers")
	elif n == 0 or n == 1:
		return 1
	
	result = 1
	for i in range(2, n + 1):
		result *= i
	
	return result
