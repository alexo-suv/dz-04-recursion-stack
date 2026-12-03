"""
Домашнее задание: простые алгоритмы сортировки.

Задание 1: сортировка пузырьком.
Задание 2: сортировка выбором.
Задание 3: сортировка вставками и сравнение скорости трёх алгоритмов
(замеры + график зависимости времени от размера списка).
"""

import random
import time
import matplotlib.pyplot as plt


# ---------- Задание 1. Сортировка пузырьком ----------

def bubble_sort(lst):
    """
    Сортировка пузырьком.

    Каждый проход сравнивает соседние элементы и меняет их местами,
    если они стоят в неправильном порядке — наибольший элемент
    "всплывает" в конец списка.

    Сложность:
        Время — O(n^2) в среднем и худшем случае; лучший случай
        (уже отсортированный список) — O(n) благодаря флагу swapped.
        Память — O(1): сортируем копию входного списка на месте.
    """
    result = list(lst)  # не изменяем входной список
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:  # обменов не было — список уже отсортирован
            break
    return result


# ---------- Задание 2. Сортировка выбором ----------

def selection_sort(lst):
    """
    Сортировка выбором.

    На каждом шаге ищет минимальный элемент в неотсортированной части
    и ставит его на первое место этой части.

    Сложность:
        Время — O(n^2): сравнений всегда ровно n*(n-1)/2 независимо
        от исходных данных; обменов не больше n-1.
        Память — O(1).
    """
    result = list(lst)
    n = len(result)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        if min_idx != i:
            result[i], result[min_idx] = result[min_idx], result[i]
    return result


# ---------- Задание 3. Сортировка вставками и сравнение ----------

def insertion_sort(lst):
    """
    Сортировка вставками.

    Берёт элементы по одному и вставляет каждый на нужное место
    в уже отсортированной части списка.

    Сложность:
        Время — O(n^2) в худшем случае; на почти отсортированных
        данных близко к O(n).
        Память — O(1).
    """
    result = list(lst)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


# ---------- Проверка корректности ----------

if __name__ == "__main__":
    test_lists = [
        [],
        [1],
        [3, 1, 2],
        [5, 5, 5, 5],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [random.randint(0, 100) for _ in range(50)],
    ]
    for lst in test_lists:
        assert bubble_sort(lst) == sorted(lst)
        assert selection_sort(lst) == sorted(lst)
        assert insertion_sort(lst) == sorted(lst)
    print("Проверка корректности: все три сортировки работают верно")

    # ---------- Замеры скорости ----------
    sizes = [100, 500, 1000, 2000, 4000]
    runs = 3
    times = {"bubble": [], "selection": [], "insertion": []}

    random.seed(42)
    for n in sizes:
        for name, func in (("bubble", bubble_sort),
                           ("selection", selection_sort),
                           ("insertion", insertion_sort)):
            total = 0.0
            for _ in range(runs):
                data = [random.randint(0, 10**6) for _ in range(n)]
                start = time.perf_counter()
                func(data)
                total += time.perf_counter() - start
            times[name].append(total / runs)

    print(f"\nЗамеры (среднее время, {runs} прогона на размер):")
    print(f"{'Размер':>8} | {'Пузырёк, с':>11} | {'Выбор, с':>11} | {'Вставки, с':>11}")
    for n, tb, ts, ti in zip(sizes, times["bubble"],
                             times["selection"], times["insertion"]):
        print(f"{n:>8} | {tb:>11.5f} | {ts:>11.5f} | {ti:>11.5f}")

    # ---------- График ----------
    plt.figure(figsize=(8, 5))
    plt.plot(sizes, times["bubble"], 'o-', label='Пузырёк O(n^2)')
    plt.plot(sizes, times["selection"], 's-', label='Выбор O(n^2)')
    plt.plot(sizes, times["insertion"], '^-', label='Вставки O(n^2)')
    plt.xlabel('Размер списка n')
    plt.ylabel('Время сортировки (секунды)')
    plt.title('Сравнение простых алгоритмов сортировки')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('sorting_comparison.png', dpi=150)
    print("\nГрафик сохранён в файл sorting_comparison.png")
