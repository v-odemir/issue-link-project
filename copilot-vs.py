class CopilotVS:
    @staticmethod
    def bubble_sort(values: list) -> list:
        """Return a new list sorted in ascending order using bubble sort."""
        result = list(values)

        for end in range(len(result) - 1, 0, -1):
            swapped = False
            for index in range(end):
                if result[index] > result[index + 1]:
                    result[index], result[index + 1] = result[index + 1], result[index]
                    swapped = True
            if not swapped:
                break

        return result

    @staticmethod
    def quick_sort(values: list) -> list:
        """Return a new list sorted in ascending order using quick sort."""
        result = list(values)
        if len(result) < 2:
            return result

        ranges = [(0, len(result) - 1)]
        while ranges:
            low, high = ranges.pop()
            left, right = low, high
            pivot = result[(low + high) // 2]

            while left <= right:
                while result[left] < pivot:
                    left += 1
                while result[right] > pivot:
                    right -= 1
                if left <= right:
                    result[left], result[right] = result[right], result[left]
                    left += 1
                    right -= 1

            if low < right:
                ranges.append((low, right))
            if left < high:
                ranges.append((left, high))

            if low == high:
                break

        return result


    @staticmethod
    def quick_sort_recursive(values: list) -> list:
        """Return a new list sorted in ascending order using recursive quick sort."""
        if len(values) < 2:
            return values
        pivot = values[len(values) // 2]
        left = [x for x in values if x < pivot]
        middle = [x for x in values if x == pivot]
        right = [x for x in values if x > pivot]
        end = len(values) - 1
        print(f"Sorting: {values}, Pivot: {pivot}, Left: {left}, Middle: {middle}, Right: {right}")
        return CopilotVS.quick_sort_recursive(left) + middle + CopilotVS.quick_sort_recursive(right)

    @staticmethod
    def bubble_sort(values: list) -> list:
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
    