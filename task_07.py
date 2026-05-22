import random
from collections import Counter


ANALYTIC_PROBABILITIES = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}

# Функція для симуляції кидків двох гральних кубиків
def simulate_dice_rolls(num_rolls):
    results = Counter()
    while num_rolls > 0:
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        results[total] += 1
        num_rolls -= 1

    return results

# Функція для обчислення ймовірностей на основі результатів симуляції
def calculate_probabilities(results, total_rolls):
    probabilities = {}
    for total in range(2, 13):
        count = results.get(total, 0)
        probabilities[total] = count / total_rolls * 100  # Відсоткова ймовірність
    return probabilities

# Функція для виведення порівняльної таблиці
def print_comparison_table(results, probabilities, total_rolls):
    print(f"Кількість кидків: {total_rolls}")
    print("Сума\tМонте-Карло\tАналітично\tАбс. відхилення\tКількість")

    for total in range(2, 13):
        simulated = probabilities[total]
        analytic = ANALYTIC_PROBABILITIES[total] * 100
        deviation = abs(simulated - analytic)
        count = results.get(total, 0)
        print(f"{total}\t{simulated:>9.4f}%\t{analytic:>9.4f}%\t{deviation:>13.4f}%\t{count}")


if __name__ == "__main__":
    num_rolls = 1_000_000  # Велика вибірка для методу Монте-Карло
    results = simulate_dice_rolls(num_rolls)
    probabilities = calculate_probabilities(results, num_rolls)

    print_comparison_table(results, probabilities, num_rolls)

