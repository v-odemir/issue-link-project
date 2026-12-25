def bubble_sort(numbers: list[int]) -> list[int]:
    """Sayıları küçükten büyüğe sıralayıp yeni bir liste döndürür."""
    result = numbers.copy()
    end = len(result) - 1
    while end > 0:
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
        end -= 1
    return result
