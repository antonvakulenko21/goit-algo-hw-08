class Node:
    """Tree node."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    """Insert value into BST."""
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root


def find_min_value(root):
    """Find minimum value in BST."""
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left
    return current.value


def sum_tree_values(root):
    """Find sum of all tree values."""
    if root is None:
        return 0
    return root.value + sum_tree_values(root.left) + sum_tree_values(root.right)


def main():
    values = [15, 10, 20, 8, 12, 17, 25]
    root = None

    for value in values:
        root = insert(root, value)

    print("Tree values:", values)
    print("Minimum value:", find_min_value(root))
    print("Sum of values:", sum_tree_values(root))


if __name__ == "__main__":
    main()
