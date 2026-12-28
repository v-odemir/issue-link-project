def bubble_sort(values):
    items = list(values)
    end = len(items) - 1
    while end > 0:
        swapped = False
        i = 0
        while i < end:
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
            i += 1
        if not swapped:
            break
        end -= 1
    return items


if __name__ == "__main__":
    print(bubble_sort([5, 1, 4, 2, 8]))
