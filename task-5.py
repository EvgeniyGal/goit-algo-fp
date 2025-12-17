import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(
        tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors
    )
    plt.show()


def get_color(step, total):
    """
    Генерує колір у форматі RGB HEX.
    Чим більший крок (step), тим світлішим стає колір.
    """
    # Базовий колір: #1296F0 (синій)
    # Змінюємо інтенсивність від темного (мале значення) до світлого
    base_r = 18
    base_g = 150
    base_b = 240

    # Розрахунок освітлення: додаємо білого кольору пропорційно кроку
    ratio = step / total
    r = int(base_r + (255 - base_r) * ratio)
    g = int(base_g + (255 - base_g) * ratio)
    b = int(base_b + (255 - base_b) * ratio)

    return f"#{r:02x}{g:02x}{b:02x}"


def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


# Алгоритм обходу в ширину (BFS) з використанням черги
def bfs_visual(root):
    if not root:
        return

    total_nodes = count_nodes(root)
    queue = [root]
    step = 0

    print("Початок BFS...")
    while queue:
        node = queue.pop(0)  # Черга: перший прийшов — перший пішов
        node.color = get_color(step, total_nodes)
        step += 1

        # Візуалізація поточного стану
        draw_tree(root, title=f"BFS Step {step}: Node {node.val}")

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)


# Алгоритм обходу в глибину (DFS) з використанням стека
def dfs_visual(root):
    if not root:
        return

    total_nodes = count_nodes(root)
    stack = [root]
    step = 0

    print("Початок DFS...")
    while stack:
        node = stack.pop()  # Стек: останній прийшов — перший пішов
        node.color = get_color(step, total_nodes)
        step += 1

        # Візуалізація поточного стану
        draw_tree(root, title=f"DFS Step {step}: Node {node.val}")

        # Додаємо правий, потім лівий, щоб лівий вискочив першим (традиційний DFS)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)


def reset_tree_colors(node):
    if node:
        node.color = "skyblue"
        reset_tree_colors(node.left)
        reset_tree_colors(node.right)


# Тестування
if __name__ == "__main__":
    # Побудова дерева
    root = Node(0)
    root.left = Node(1)
    root.right = Node(2)
    root.left.left = Node(3)
    root.left.right = Node(4)
    root.right.left = Node(5)
    root.right.right = Node(6)

    # 1. Тест BFS
    bfs_visual(root)

    # Скидаємо кольори для наступного тесту
    reset_tree_colors(root)

    # 2. Тест DFS
    dfs_visual(root)
