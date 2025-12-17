import heapq


def dijkstra(graph, start):
    # Ініціалізація відстаней (нескінченність для всіх, крім старту)
    distances = {node: float("infinity") for node in graph}
    distances[start] = 0
    # Пріоритетна черга: (відстань, вершина)
    pq = [(0, start)]

    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        if curr_dist > distances[curr_node]:
            continue

        for neighbor, weight in graph[curr_node].items():
            distance = curr_dist + weight
            # Якщо знайдено коротший шлях — оновлюємо
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances


if __name__ == "__main__":
    graph = {
        "A": {"B": 5, "C": 2},
        "B": {"D": 4, "E": 2},
        "C": {"B": 8, "D": 7},
        "D": {"E": 6, "F": 3},
        "E": {"F": 1},
        "F": {},
    }
    print(f"Відстані від точки A: {dijkstra(graph, 'A')}")
