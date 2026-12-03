"""
Домашнее задание: массивы и бинарный поиск.

Задание 1: реализация бинарного поиска.
Задание 2: анализ временной и пространственной сложности (см. docstring и README).
Задание 3: список из 100 случайных чисел и поиск нескольких значений.
Задание 4: сравнение скорости бинарного и линейного поиска + график.
"""

import random
import time
import matplotlib.pyplot as plt


# ---------- Задание 1. Бинарный поиск ----------

def binary_search(sorted_list, target):
    """
    Бинарный поиск в отсортированном списке.

    Возвращает индекс элемента target или -1, если элемент не найден.

    Сложность:
        Время — O(log n): на каждом шаге область поиска сокращается
        вдвое, поэтому максимум log2(n) сравнений.
        Память — O(1): итеративная версия хранит только три переменные
        (left, right, mid) и не создаёт новых структур.
    """
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def linear_search(lst, target):
    """
    Линейный поиск — для сравнения в задании 4.

    Сложность: время O(n) — в худшем случае просматриваем весь список;
    память O(1).
    """
    for i, val in enumerate(lst):
        if val == target:
            return i
    return -1


# ---------- Задание 3. Список из 100 случайных чисел ----------

random.seed(42)  # фиксированный seed — результаты воспроизводимы
numbers = sorted(random.randint(0, 1000) for _ in range(100))

print("Список (первые 20 элементов):", numbers[:20], "...")
print("\nРезультаты бинарного поиска:")
test_values = [numbers[0], numbers[25], numbers[50], numbers[99], 500, 1001, -5]
for v in test_values:
    idx = binary_search(numbers, v)
    print(f"  Значение {v:>5}: индекс {idx:>3}"
          + (" (найдено)" if idx != -1 else " (не найдено)"))


# ---------- Задание 4. Сравнение скорости ----------

sizes = [10**3, 10**4, 10**5, 10**6]
binary_times, linear_times = [], []

for n in sizes:
    data = list(range(n))
    targets = [random.randint(0, n * 2) for _ in range(300)]

    start = time.perf_counter()
    for t in targets:
        binary_search(data, t)
    binary_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    for t in targets:
        linear_search(data, t)
    linear_times.append(time.perf_counter() - start)

print("\nЗамеры (300 поисков на каждом размере):")
print(f"{'Размер':>10} | {'Бинарный, с':>12} | {'Линейный, с':>12} | {'Ускорение':>12}")
for n, bt, lt in zip(sizes, binary_times, linear_times):
    print(f"{n:>10} | {bt:>12.6f} | {lt:>12.6f} | {lt / bt:>11.1f}x")

plt.figure(figsize=(8, 5))
plt.plot(sizes, binary_times, 'o-', label='Бинарный поиск O(log n)')
plt.plot(sizes, linear_times, 's-', label='Линейный поиск O(n)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Размер списка n')
plt.ylabel('Время (секунды), лог. шкала')
plt.title('Сравнение времени поиска: бинарный vs линейный')
plt.legend()
plt.grid(True, which='both', alpha=0.3)
plt.tight_layout()
plt.savefig('search_comparison.png', dpi=150)
print("\nГрафик сохранён в файл search_comparison.png")
