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


def get_sum(node):
    """
    Знаходить суму всіх значень у двійковому дереві.
    """
    if node is None:
        return 0

    # Сума дерева = значення поточного вузла + сума лівого піддерева + сума правого піддерева
    return node.val + get_sum(node.left) + get_sum(node.right)


if __name__ == "__main__":
    # Створення дерева та додавання елементів
    root = Node(20)
    root = insert(root, 10)
    root = insert(root, 30)
    root = insert(root, 5)
    root = insert(root, 15)
    root = insert(root, 25)
    root = insert(root, 35)

    # Знаходження суми значень
    total_sum = get_sum(root)
    print(f"Сума всіх значень в дереві: {total_sum}")
