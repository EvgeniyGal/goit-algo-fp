import random


def simulate_dice(n=100000):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(n):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1

    # Розрахунок ймовірностей у відсотках
    return {k: (v / n) * 100 for k, v in counts.items()}


if __name__ == "__main__":
    trials = 100000
    res = simulate_dice(trials)
    print(f"Результати симуляції ({trials} кидків):")
    print(f"{'Сума':<5} | {'Ймовірність (%)':<15}")
    print("-" * 25)
    for s in range(2, 13):
        print(f"{s:<5} | {res[s]:.2f}%")
