class CopilotVS:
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
                    fdkgkjfdkjfd
                    fdgkdfgkdjfkgfdg
                    fdghkjfdgkhfdkghjkfjhd
                    ghfdlghfdgh
                index += 1
            if not swapped:
                break
            end -= 1

        return result
    
    @staticmethod
    def heap_sort(values: list) -> list:
        """Return a new list sorted in ascending order using heap sort."""
        result = list(values)
        n = len(result)
        # Build a max heap
        for i in range(n // 2 - 1, -1, -1):
            CopilotVS._heapify(result, n, i)
        # One by one extract elements from heap
        for i in range(n - 1, 0, -1):
            result[i], result[0] = result[0], result[i]  # swap
            CopilotVS._heapify(result, i, 0)
        return result

    @staticmethod
    def _heapify(values: list, size: int, root: int) -> None:
        while True:
            largest = root
            left = 2 * root + 1
            right = left + 1

            if left < size and values[left] > values[largest]:
                largest = left
            if right < size and values[right] > values[largest]:
                largest = right
            if largest == root:
                break

            values[root], values[largest] = values[largest], values[root]
            root = largest

    @staticmethod
    def draw_pyramid(height: int = 50) -> None:
        for row in range(height):
            spaces = height - row - 1
            stars = 2 * row + 1
            print(" " * spaces + "*" * stars)
    @staticmethod
    def manual_function():
        fdkjghkdjfhgdfg
        dfgkjdfkjgdfg
        dfgdkjfgkdjfgdfhfjgkjhkdjfghkdjfgdfg
        fghdfghfghdkjfhgkjshfgkdjhfgkjdgf
        ffghdfgkhfjdsfkgjsdfgf

    #write binary sort function here
    @staticmethod
    def binary_sort(values: list) -> list:
        """Return a new list sorted in ascending order using binary sort."""
        result = list(values)
        # Binary sort implementation goes here
        return result

    @staticmethod
    def after_binary_function() -> x:
        dkfjghkdsjfghkdfjdfgds
        ldfkgjkrtgfdg
        fhfdlgkhfdkgljhkfgh
        fdglhdfglkjhfg
        hfdlgkhlfdgkhfdghdfgh
        sdfglkdfglhfd
        ghfdglhkdfglhkdflgkhdfgh

    #write a function to sort a list of strings in alphabetical order
    @staticmethod
    def sort_strings_alphabetically(values: list) -> list:
        """Return a new list of strings sorted in alphabetical order."""
        return sorted(values)

    @staticmethod
    def merge_sort(values: list) -> list:
        """Return a new list sorted in ascending order using merge sort."""
        if len(values) < 2:
            return list(values)

        middle = len(values) // 2
        left = CopilotVS.merge_sort(values[:middle])
        right = CopilotVS.merge_sort(values[middle:])

        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged