import heapq


def min_cost_to_connect_cables(cables):
    """
    Знаходить мінімальні витрати на з'єднання кабелів.
    Використовує мін-купу (min-heap) для завжди найдешевших з'єднань.
    """
    # Якщо кабелів немає або він лише один, то витрат на з'єднання немає
    if not cables or len(cables) == 1:
        return 0

    # Перетворюємо список на мін-купу (min-heap)
    heapq.heapify(cables)

    total_cost = 0

    # Працюємо, поки не залишиться один цілий кабель
    while len(cables) > 1:
        # Треба взяти два найкоротші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        # Об'єднуємо їх, додаємо вартість до загальних витрат
        current_cost = first + second
        total_cost += current_cost

        # Кладемо об'єднаний кабель назад у купу
        heapq.heappush(cables, current_cost)

    return total_cost


if __name__ == "__main__":
    # Тестування
    cables = [4, 3, 2, 6]
    cost = min_cost_to_connect_cables(cables)
    print(f"Початкові кабелі: [4, 3, 2, 6]")
    print(f"Мінімальні витрати на з'єднання: {cost}")
    # 2 + 3 = 5 (сума 5), залишок [4, 5, 6]
    # 4 + 5 = 9 (сума 5+9=14), залишок [6, 9]
    # 6 + 9 = 15 (сума 14+15=29)

    another_cables = [1, 2, 5, 10, 35, 89]
    print(f"\nПочаткові кабелі: {another_cables}")
    print(
        f"Мінімальні витрати на з'єднання: {min_cost_to_connect_cables(another_cables)}"
    )
