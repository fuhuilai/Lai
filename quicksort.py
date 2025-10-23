def quicksort(arr):
    """
    快速排序算法实现
    
    参数:
        arr: 待排序的列表
        
    返回:
        排序后的列表
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)


def quicksort_inplace(arr, low=0, high=None):
    """
    原地快速排序算法实现（不创建新列表）
    
    参数:
        arr: 待排序的列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_index = partition(arr, low, high)
        quicksort_inplace(arr, low, pivot_index - 1)
        quicksort_inplace(arr, pivot_index + 1, high)
    
    return arr


def partition(arr, low, high):
    """
    分区函数，用于原地快速排序
    
    参数:
        arr: 待排序的列表
        low: 起始索引
        high: 结束索引
        
    返回:
        基准元素的最终位置
    """
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    test_arr1 = [64, 34, 25, 12, 22, 11, 90]
    print("原始数组:", test_arr1)
    print("排序后 (quicksort):", quicksort(test_arr1))
    
    test_arr2 = [64, 34, 25, 12, 22, 11, 90]
    print("\n原始数组:", test_arr2)
    quicksort_inplace(test_arr2)
    print("排序后 (quicksort_inplace):", test_arr2)
    
    test_arr3 = [3, 6, 8, 10, 1, 2, 1]
    print("\n原始数组:", test_arr3)
    print("排序后 (quicksort):", quicksort(test_arr3))
    
    test_arr4 = [5, 4, 3, 2, 1]
    print("\n原始数组:", test_arr4)
    print("排序后 (quicksort):", quicksort(test_arr4))
    
    test_arr5 = []
    print("\n原始数组:", test_arr5)
    print("排序后 (quicksort):", quicksort(test_arr5))
    
    test_arr6 = [42]
    print("\n原始数组:", test_arr6)
    print("排序后 (quicksort):", quicksort(test_arr6))
