"""
简单示例 - Simple Example
演示如何使用排序算法
"""

from sorting_algorithms import quick_sort, merge_sort, bubble_sort

if __name__ == "__main__":
    print("=" * 50)
    print("排序算法使用示例 - Sorting Algorithm Examples")
    print("=" * 50)
    
    test_array = [64, 34, 25, 12, 22, 11, 90]
    
    print(f"\n原始数组 (Original array): {test_array}")
    
    print(f"\n快速排序 (Quick Sort): {quick_sort(test_array)}")
    print(f"归并排序 (Merge Sort): {merge_sort(test_array)}")
    print(f"冒泡排序 (Bubble Sort): {bubble_sort(test_array)}")
    
    print("\n" + "=" * 50)
