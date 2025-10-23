"""
排序算法测试文件
Test file for sorting algorithms
"""

import random
from sorting_algorithms import (
    bubble_sort, selection_sort, insertion_sort, merge_sort,
    quick_sort, heap_sort, counting_sort, shell_sort,
    bucket_sort, radix_sort, get_all_sorting_algorithms
)


def test_sorting_algorithm(sort_func, test_data):
    """测试单个排序算法"""
    result = sort_func(test_data.copy())
    expected = sorted(test_data)
    return result == expected


def run_all_tests():
    """运行所有排序算法测试"""
    
    test_cases = [
        [],
        [1],
        [5, 2, 8, 1, 9],
        [3, 3, 3, 3],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        list(range(100, 0, -1)),
        [random.randint(0, 1000) for _ in range(50)],
    ]
    
    algorithms = get_all_sorting_algorithms()
    
    print("=" * 60)
    print("排序算法测试 - Sorting Algorithms Test")
    print("=" * 60)
    
    for name, func in algorithms.items():
        print(f"\n测试 {name}:")
        all_passed = True
        
        for i, test_data in enumerate(test_cases):
            try:
                if test_sorting_algorithm(func, test_data):
                    print(f"  ✓ 测试用例 {i + 1} 通过")
                else:
                    print(f"  ✗ 测试用例 {i + 1} 失败")
                    all_passed = False
            except Exception as e:
                print(f"  ✗ 测试用例 {i + 1} 出错: {e}")
                all_passed = False
        
        if all_passed:
            print(f"  [{name}] 所有测试通过! ✓")
        else:
            print(f"  [{name}] 部分测试失败! ✗")
    
    print("\n" + "=" * 60)
    print("测试 bucket_sort (浮点数):")
    float_test_cases = [
        [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51],
        [0.1, 0.9, 0.5, 0.3, 0.7],
    ]
    
    for i, test_data in enumerate(float_test_cases):
        result = bucket_sort(test_data)
        expected = sorted(test_data)
        if result == expected:
            print(f"  ✓ 浮点数测试用例 {i + 1} 通过")
        else:
            print(f"  ✗ 浮点数测试用例 {i + 1} 失败")
    
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()
