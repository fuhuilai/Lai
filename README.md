# Python 排序算法实现 (Python Sorting Algorithms)

这个项目实现了多种经典的排序算法，使用Python编写，包含详细的中英文注释和性能分析。

This project implements various classic sorting algorithms in Python with detailed bilingual comments and performance analysis.

## 📚 已实现的排序算法 (Implemented Algorithms)

### 1. 冒泡排序 (Bubble Sort)
- **时间复杂度**: O(n²)
- **空间复杂度**: O(1)
- **稳定性**: 稳定
- **描述**: 重复遍历数组，比较相邻元素并交换，直到数组有序

### 2. 选择排序 (Selection Sort)
- **时间复杂度**: O(n²)
- **空间复杂度**: O(1)
- **稳定性**: 不稳定
- **描述**: 每次从未排序部分选择最小元素，放到已排序部分的末尾

### 3. 插入排序 (Insertion Sort)
- **时间复杂度**: O(n²)
- **空间复杂度**: O(1)
- **稳定性**: 稳定
- **描述**: 将元素逐个插入到已排序部分的正确位置

### 4. 归并排序 (Merge Sort)
- **时间复杂度**: O(n log n)
- **空间复杂度**: O(n)
- **稳定性**: 稳定
- **描述**: 分治算法，将数组分成两半，递归排序后合并

### 5. 快速排序 (Quick Sort)
- **时间复杂度**: 平均 O(n log n), 最坏 O(n²)
- **空间复杂度**: O(log n)
- **稳定性**: 不稳定
- **描述**: 选择基准元素，将数组分区，递归排序各分区

### 6. 堆排序 (Heap Sort)
- **时间复杂度**: O(n log n)
- **空间复杂度**: O(1)
- **稳定性**: 不稳定
- **描述**: 利用堆数据结构进行排序

### 7. 计数排序 (Counting Sort)
- **时间复杂度**: O(n + k), k为数据范围
- **空间复杂度**: O(k)
- **稳定性**: 稳定
- **描述**: 统计每个元素出现的次数，适用于整数排序

### 8. 希尔排序 (Shell Sort)
- **时间复杂度**: O(n log n) ~ O(n²)
- **空间复杂度**: O(1)
- **稳定性**: 不稳定
- **描述**: 插入排序的改进版，使用间隔序列

### 9. 桶排序 (Bucket Sort)
- **时间复杂度**: 平均 O(n + k), 最坏 O(n²)
- **空间复杂度**: O(n + k)
- **稳定性**: 取决于桶内排序算法
- **描述**: 将数据分配到不同的桶中，适用于均匀分布的数据

### 10. 基数排序 (Radix Sort)
- **时间复杂度**: O(d * (n + k)), d为数字位数
- **空间复杂度**: O(n + k)
- **稳定性**: 稳定
- **描述**: 按位数进行排序，适用于整数

## 🚀 使用方法 (Usage)

### 基本使用 (Basic Usage)

```python
from sorting_algorithms import quick_sort, merge_sort, bubble_sort

# 对数组进行排序
arr = [64, 34, 25, 12, 22, 11, 90]

# 使用快速排序
sorted_arr = quick_sort(arr)
print(sorted_arr)  # [11, 12, 22, 25, 34, 64, 90]

# 使用归并排序
sorted_arr = merge_sort(arr)
print(sorted_arr)  # [11, 12, 22, 25, 34, 64, 90]
```

### 运行测试 (Run Tests)

```bash
python test_sorting.py
```

### 运行演示 (Run Demo)

```bash
python demo.py
```

## 📊 性能对比 (Performance Comparison)

不同算法在不同数据规模下的性能表现各不相同：

- **小数据集 (< 100)**: 插入排序、选择排序等简单算法表现较好
- **大数据集**: 快速排序、归并排序、堆排序等高效算法更优
- **特殊数据**: 
  - 几乎有序: 插入排序表现优秀
  - 整数范围小: 计数排序、基数排序表现优秀
  - 均匀分布: 桶排序表现优秀

## 📁 项目结构 (Project Structure)

```
.
├── README.md                # 项目文档
├── sorting_algorithms.py   # 排序算法实现
├── test_sorting.py         # 测试文件
├── demo.py                 # 演示文件
└── .gitignore             # Git忽略文件
```

## 🔧 环境要求 (Requirements)

- Python 3.6+
- 无额外依赖

## 📖 学习资源 (Learning Resources)

每个算法都包含：
- 详细的中英文注释
- 时间和空间复杂度分析
- 稳定性说明
- 适用场景建议

## 🤝 贡献 (Contributing)

欢迎提交问题和改进建议！

## 📝 许可证 (License)

本项目仅用于学习目的。

---

**学习快乐！Happy Learning!** 🎓
