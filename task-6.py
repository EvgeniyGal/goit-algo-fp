items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(data, budget):
    # Сортування за співвідношенням калорії/вартість
    sorted_items = sorted(
        data.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True
    )
    res, total_cal = [], 0
    for name, info in sorted_items:
        if budget >= info["cost"]:
            budget -= info["cost"]
            total_cal += info["calories"]
            res.append(name)
    return res, total_cal


def dynamic_programming(data, budget):
    names = list(data.keys())
    costs = [data[n]["cost"] for n in names]
    cals = [data[n]["calories"] for n in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i - 1] <= w:
                dp[i][w] = max(cals[i - 1] + dp[i - 1][w - costs[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # Відновлення обраних страв
    selected = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= costs[i - 1]

    return selected, dp[n][budget]


if __name__ == "__main__":
    print(f"Жадібний (100грн): {greedy_algorithm(items, 100)}")
    print(f"Динаміка (100грн): {dynamic_programming(items, 100)}")
