"""Üç farklı sıralama algoritması içeren örnek modül."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def bubble_sort(items: list[T]) -> list[T]:
    """Kabarcık sıralaması (Bubble Sort) ile yeni bir sıralı liste döndürür."""
    arr = list(items)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def merge_sort(items: list[T]) -> list[T]:
    """Birleştirmeli sıralama (Merge Sort) ile yeni bir sıralı liste döndürür."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[T], right: list[T]) -> list[T]:
    result: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items: list[T]) -> list[T]:
    """Hızlı sıralama (Quick Sort) ile yeni bir sıralı liste döndürür."""
    if len(items) <= 1:
        return list(items)

    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    expected = sorted(sample)

    for name, fn in (
        ("Bubble Sort", bubble_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
    ):
        output = fn(sample)
        assert output == expected, f"{name} başarısız: {output}"
        print(f"{name}: {output}")

        print(f"{name} başarıyla tamamlandı.")


# Sıralama algoritmalarını örnek veriyle test eder ve sonuçları doğrular.
if __name__ == "__main__":
   sample     = [64, 34, 25, 12, 22, 11, 90]
   expected   = sorted(sample)

   for name, fn in (
      ("Bubble Sort", bubble_sort),
      ("Merge Sort", merge_sort),
      ("Quick Sort", quick_sort),
   ):
      output = fn(sample)
      assert output == expected, f"{name} başarısız: {output}"
      print(f"{name}: {output}")
      print(f"{name} başarıyla tamamlandı.")