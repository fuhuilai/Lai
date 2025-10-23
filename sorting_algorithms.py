"""
Python实现的各种排序算法集合
Collection of various sorting algorithms implemented in Python
"""

from typing import List, Callable


def bubble_sort(arr: List[int]) -> List[int]:
    """
    冒泡排序 - Bubble Sort
    时间复杂度: O(n²)
    空间复杂度: O(1)
    稳定性: 稳定
    """
    result = arr.copy()
    n = len(result)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    
    return result


def selection_sort(arr: List[int]) -> List[int]:
    """
    选择排序 - Selection Sort
    时间复杂度: O(n²)
    空间复杂度: O(1)
    稳定性: 不稳定
    """
    result = arr.copy()
    n = len(result)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    
    return result


def insertion_sort(arr: List[int]) -> List[int]:
    """
    插入排序 - Insertion Sort
    时间复杂度: O(n²)
    空间复杂度: O(1)
    稳定性: 稳定
    """
    result = arr.copy()
    
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    
    return result


def merge_sort(arr: List[int]) -> List[int]:
    """
    归并排序 - Merge Sort
    时间复杂度: O(n log n)
    空间复杂度: O(n)
    稳定性: 稳定
    """
    if len(arr) <= 1:
        return arr.copy()
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return _merge(left, right)


def _merge(left: List[int], right: List[int]) -> List[int]:
    """归并排序的辅助函数：合并两个已排序的数组"""
    result = []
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


def quick_sort(arr: List[int]) -> List[int]:
    """
    快速排序 - Quick Sort
    时间复杂度: 平均 O(n log n), 最坏 O(n²)
    空间复杂度: O(log n)
    稳定性: 不稳定
    """
    result = arr.copy()
    _quick_sort_helper(result, 0, len(result) - 1)
    return result


def _quick_sort_helper(arr: List[int], low: int, high: int) -> None:
    """快速排序的辅助函数"""
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort_helper(arr, low, pi - 1)
        _quick_sort_helper(arr, pi + 1, high)


def _partition(arr: List[int], low: int, high: int) -> int:
    """快速排序的分区函数"""
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def heap_sort(arr: List[int]) -> List[int]:
    """
    堆排序 - Heap Sort
    时间复杂度: O(n log n)
    空间复杂度: O(1)
    稳定性: 不稳定
    """
    result = arr.copy()
    n = len(result)
    
    for i in range(n // 2 - 1, -1, -1):
        _heapify(result, n, i)
    
    for i in range(n - 1, 0, -1):
        result[0], result[i] = result[i], result[0]
        _heapify(result, i, 0)
    
    return result


def _heapify(arr: List[int], n: int, i: int) -> None:
    """堆排序的辅助函数：维护堆性质"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _heapify(arr, n, largest)


def counting_sort(arr: List[int]) -> List[int]:
    """
    计数排序 - Counting Sort
    时间复杂度: O(n + k), k为数据范围
    空间复杂度: O(k)
    稳定性: 稳定
    适用于非负整数排序
    """
    if not arr:
        return []
    
    max_val = max(arr)
    min_val = min(arr)
    range_size = max_val - min_val + 1
    
    count = [0] * range_size
    output = [0] * len(arr)
    
    for num in arr:
        count[num - min_val] += 1
    
    for i in range(1, len(count)):
        count[i] += count[i - 1]
    
    for num in reversed(arr):
        index = num - min_val
        output[count[index] - 1] = num
        count[index] -= 1
    
    return output


def shell_sort(arr: List[int]) -> List[int]:
    """
    希尔排序 - Shell Sort
    时间复杂度: O(n log n) ~ O(n²)，取决于间隔序列
    空间复杂度: O(1)
    稳定性: 不稳定
    """
    result = arr.copy()
    n = len(result)
    gap = n // 2
    
    while gap > 0:
        for i in range(gap, n):
            temp = result[i]
            j = i
            while j >= gap and result[j - gap] > temp:
                result[j] = result[j - gap]
                j -= gap
            result[j] = temp
        gap //= 2
    
    return result


def bucket_sort(arr: List[float], bucket_count: int = 10) -> List[float]:
    """
    桶排序 - Bucket Sort
    时间复杂度: 平均 O(n + k), 最坏 O(n²)
    空间复杂度: O(n + k)
    稳定性: 取决于桶内排序算法
    适用于均匀分布的浮点数
    """
    if not arr:
        return []
    
    min_val = min(arr)
    max_val = max(arr)
    bucket_range = (max_val - min_val) / bucket_count
    
    buckets = [[] for _ in range(bucket_count)]
    
    for num in arr:
        if num == max_val:
            buckets[-1].append(num)
        else:
            index = int((num - min_val) / bucket_range)
            buckets[index].append(num)
    
    result = []
    for bucket in buckets:
        result.extend(sorted(bucket))
    
    return result


def radix_sort(arr: List[int]) -> List[int]:
    """
    基数排序 - Radix Sort
    时间复杂度: O(d * (n + k)), d为数字位数
    空间复杂度: O(n + k)
    稳定性: 稳定
    适用于非负整数
    """
    if not arr:
        return []
    
    result = arr.copy()
    max_val = max(result)
    exp = 1
    
    while max_val // exp > 0:
        _counting_sort_by_digit(result, exp)
        exp *= 10
    
    return result


def _counting_sort_by_digit(arr: List[int], exp: int) -> None:
    """基数排序的辅助函数：按指定位数进行计数排序"""
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    for num in arr:
        index = (num // exp) % 10
        count[index] += 1
    
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
    
    for i in range(n):
        arr[i] = output[i]


def get_all_sorting_algorithms() -> dict[str, Callable]:
    """返回所有排序算法的字典"""
    return {
        'bubble_sort': bubble_sort,
        'selection_sort': selection_sort,
        'insertion_sort': insertion_sort,
        'merge_sort': merge_sort,
        'quick_sort': quick_sort,
        'heap_sort': heap_sort,
        'counting_sort': counting_sort,
        'shell_sort': shell_sort,
        'radix_sort': radix_sort,
    }
