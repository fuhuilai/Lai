"""
排序算法演示
Demonstration of sorting algorithms
"""

import time
import random
from sorting_algorithms import (
    bubble_sort, selection_sort, insertion_sort, merge_sort,
    quick_sort, heap_sort, counting_sort, shell_sort, radix_sort
)


def benchmark_sort(sort_func, data, name):
    """对排序算法进行基准测试"""
    test_data = data.copy()
    start_time = time.time()
    result = sort_func(test_data)
    end_time = time.time()
    
    elapsed_time = (end_time - start_time) * 1000
    return elapsed_time, result


def demonstrate_sorting():
    """演示各种排序算法"""
    
    print("=" * 70)
    print("排序算法演示 - Sorting Algorithms Demonstration")
    print("=" * 70)
    
    test_array = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 23, 36, 18, 77, 32]
    print(f"\n原始数组: {test_array}")
    print(f"数组长度: {len(test_array)}")
    
    algorithms = [
        ("冒泡排序 (Bubble Sort)", bubble_sort),
        ("选择排序 (Selection Sort)", selection_sort),
        ("插入排序 (Insertion Sort)", insertion_sort),
        ("归并排序 (Merge Sort)", merge_sort),
        ("快速排序 (Quick Sort)", quick_sort),
        ("堆排序 (Heap Sort)", heap_sort),
        ("计数排序 (Counting Sort)", counting_sort),
        ("希尔排序 (Shell Sort)", shell_sort),
        ("基数排序 (Radix Sort)", radix_sort),
    ]
    
    print("\n" + "-" * 70)
    print("小数据集排序结果:")
    print("-" * 70)
    
    for name, func in algorithms:
        elapsed, result = benchmark_sort(func, test_array, name)
        print(f"{name:40} 耗时: {elapsed:.4f}ms")
        print(f"  结果: {result}")
    
    print("\n" + "=" * 70)
    print("大数据集性能对比 (1000个随机数)")
    print("=" * 70)
    
    large_array = [random.randint(0, 10000) for _ in range(1000)]
    
    print(f"\n{'算法名称':40} {'耗时 (ms)':>15}")
    print("-" * 70)
    
    for name, func in algorithms:
        elapsed, _ = benchmark_sort(func, large_array, name)
        print(f"{name:40} {elapsed:>15.4f}")
    
    print("\n" + "=" * 70)
    print("特殊情况测试")
    print("=" * 70)
    
    special_cases = [
        ("空数组", []),
        ("单个元素", [42]),
        ("已排序数组", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ("逆序数组", [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
        ("重复元素", [5, 5, 5, 5, 5, 5, 5]),
    ]
    
    for case_name, test_data in special_cases:
        print(f"\n{case_name}:")
        print(f"  输入: {test_data}")
        result = quick_sort(test_data)
        print(f"  输出: {result}")


def compare_algorithms():
    """比较不同规模数据下各算法的性能"""
    
    print("\n" + "=" * 70)
    print("不同数据规模性能对比")
    print("=" * 70)
    
    data_sizes = [10, 50, 100, 500, 1000]
    fast_algorithms = [
        ("归并排序", merge_sort),
        ("快速排序", quick_sort),
        ("堆排序", heap_sort),
    ]
    
    print(f"\n{'数据规模':>10} ", end="")
    for name, _ in fast_algorithms:
        print(f"{name:>15}", end="")
    print()
    print("-" * 70)
    
    for size in data_sizes:
        test_data = [random.randint(0, 10000) for _ in range(size)]
        print(f"{size:>10} ", end="")
        
        for name, func in fast_algorithms:
            elapsed, _ = benchmark_sort(func, test_data, name)
            print(f"{elapsed:>14.4f}ms", end="")
        print()


if __name__ == "__main__":
    demonstrate_sorting()
    compare_algorithms()
    
    print("\n" + "=" * 70)
    print("演示完成!")
    print("=" * 70)
