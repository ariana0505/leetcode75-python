class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(node, min_val=float('-inf'), max_val=float('inf')):
    # La pila permite revisar arboles profundos sin recursion.
    pila = [(node, min_val, max_val)]
    while pila:
        actual, minimo, maximo = pila.pop()
        if not actual:
            continue
        if not minimo < actual.val < maximo:
            return False
        pila.append((actual.left, minimo, actual.val))
        pila.append((actual.right, actual.val, maximo))
    return True


if __name__ == '__main__':
    print(is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3))))  # True
    print(is_valid_bst(TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))))  # False
