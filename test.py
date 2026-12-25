print("test")
print("test1")
print("test2")
print("test3")
print("test4")
print("test5")
print("test6")
print("test7")
print("test8")
print("test9")
print("test10")
print("test11")
print("test12")
print("test13")
print("test14")
print("test15")
print("test16")
print("test17")
print("test18")
print("test19")
print("test20")
print("test21")
print("test22")
print("test23")
print("test24")
print("test25")
print("test26")
print("test27")
print("test28")
print("test29")


def chunk_list(items, size):
    """Split items into consecutive chunks of the given size.

    The last chunk may be shorter than size.
    """
    if size <= 0:
        raise ValueError("size must be a positive integer")
    items = list(items)
    return [items[i:i + size] for i in range(0, len(items), size)]


def flatten_list(nested):
    """Flatten one level of nesting into a single list.

    Example: [[1, 2], [3]] -> [1, 2, 3]
    """
    result = []
    for sub in nested:
        result.extend(sub)
    return result
