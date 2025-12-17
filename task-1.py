class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if not self.head:
            self.head = Node(data)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(data)

    def print_list(self):
        current = self.head
        res = []
        while current:
            res.append(str(current.data))
            current = current.next
        print(" -> ".join(res) + " -> None")

    # 1. Реверсування списку (метод класу)
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 2. Сортування вставками (метод класу)
    def insertion_sort(self):
        sorted_head = None
        current = self.head
        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        self.head = sorted_head

    def _sorted_insert(self, head, node):
        if not head or node.data <= head.data:
            node.next = head
            return node
        curr = head
        while curr.next and curr.next.data < node.data:
            curr = curr.next
        node.next = curr.next
        current_next = curr.next  # Тимчасова змінна для наочності
        curr.next = node
        return head

    # 3. Об'єднання двох відсортованих списків
    def merge_with(self, other_list):
        dummy = Node()
        tail = dummy
        l1 = self.head
        l2 = other_list.head

        while l1 and l2:
            if l1.data <= l2.data:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        # Приєднуємо залишок, якщо один зі списків закінчився раніше
        tail.next = l1 or l2

        # Створюємо новий об'єкт списку для результату
        merged_list = LinkedList()
        merged_list.head = dummy.next
        return merged_list


# Тестування
if __name__ == "__main__":
    # Створюємо перший список
    list1 = LinkedList()
    for x in [10, 1, 5, 7]:
        list1.append(x)
    print("Список 1 до сортування:")
    list1.print_list()

    list1.insertion_sort()
    print("Список 1 після сортування:")
    list1.print_list()

    # Створюємо другий список
    list2 = LinkedList()
    for x in [3, 8, 2]:
        list2.append(x)
    list2.insertion_sort()
    print("Список 2 (відсортований):")
    list2.print_list()

    # Об'єднуємо
    print("\nРезультат об'єднання:")
    merged = list1.merge_with(list2)
    merged.print_list()

    # Реверсуємо результат
    print("\nРеверс об'єднаного списку:")
    merged.reverse()
    merged.print_list()
