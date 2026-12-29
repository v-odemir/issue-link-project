def bubble_sort(values):
    """Return a new list containing the values in ascending order."""
    result = list(values)
    n = len(result)

    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break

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
