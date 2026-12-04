# Домашнее задание: Рекурсия и стек
# Курс: Алгоритмы и структура данных

# Задание 1. Рекурсивная функция вычисления факториала числа n
def factorial(n):
    if n < 0:
        raise ValueError("Факториал определён только для неотрицательных чисел")
    # базовый случай: 0! = 1! = 1
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


# Задание 2. Рекурсивная функция суммы всех элементов списка
def recursive_sum(items):
    # базовый случай: пустой список — сумма равна 0
    if not items:
        return 0
    return items[0] + recursive_sum(items[1:])


# Задание 3. Рекурсивный бинарный поиск в отсортированном списке.
# Возвращает индекс найденного элемента или -1, если элемент не найден.
def binary_search(sorted_items, target, left=0, right=None):
    if right is None:
        right = len(sorted_items) - 1
    # базовый случай: границы пересеклись — элемента нет
    if left > right:
        return -1
    mid = (left + right) // 2
    if sorted_items[mid] == target:
        return mid
    elif sorted_items[mid] > target:
        return binary_search(sorted_items, target, left, mid - 1)
    else:
        return binary_search(sorted_items, target, mid + 1, right)


# Задание 4. Класс Stack: push, pop, is_empty, peek
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Снимает и возвращает верхний элемент стека."""
        if self.is_empty():
            raise IndexError("pop из пустого стека")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент, не снимая его со стека."""
        if self.is_empty():
            raise IndexError("peek из пустого стека")
        return self._items[-1]

    def is_empty(self):
        """Возвращает True, если стек пуст."""
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


# Демонстрация работы всех функций и класса
if __name__ == "__main__":
    # 1. Факториал
    print("Задание 1. Факториалы:")
    for n in (0, 1, 5, 10):
        print(f"  {n}! = {factorial(n)}")

    # 2. Сумма элементов списка
    numbers = [1, 2, 3, 4, 5]
    print("\nЗадание 2. Сумма элементов:")
    print(f"  Сумма {numbers} = {recursive_sum(numbers)}")
    print(f"  Сумма пустого списка = {recursive_sum([])}")

    # 3. Бинарный поиск
    sorted_list = [1, 3, 5, 7, 9, 11, 13]
    print("\nЗадание 3. Бинарный поиск:")
    print(f"  Ищем 7 в {sorted_list}: индекс {binary_search(sorted_list, 7)}")
    print(f"  Ищем 4 в {sorted_list}: {binary_search(sorted_list, 4)} (не найдено)")

    # 4. Стек
    print("\nЗадание 4. Стек:")
    stack = Stack()
    print(f"  Стек пуст? {stack.is_empty()}")
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(f"  Верхний элемент (peek): {stack.peek()}")
    print(f"  Достаём элементы: {stack.pop()}, {stack.pop()}")
    print(f"  Стек пуст? {stack.is_empty()}")
