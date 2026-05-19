class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if root.val < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root


def get_min_value(node):
    """
    Знаходитьь найменше значеня у двійковому дереві пошуку
    """
    if node is None:
        return None

    current = node
    # У двійковому дереві пошуку найменше значення завжди знаходиться в самому лівому вузлі
    while current.left is not None:
        current = current.left

    return current.val


if __name__ == "__main__":
    # Створення дерева та додавання елементів
    root = Node(20)
    root = insert(root, 10)
    root = insert(root, 30)
    root = insert(root, 5)
    root = insert(root, 15)
    root = insert(root, 25)
    root = insert(root, 35)

    # Пошук найменшого значення
    min_val = get_min_value(root)
    print(f"Найменше значення в дереві: {min_val}")
