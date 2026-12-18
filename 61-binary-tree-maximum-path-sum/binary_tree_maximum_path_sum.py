class TreeNode:
    def __init__(self, valor, izq=None, der=None):
        self.valor = valor
        self.izq = izq
        self.der = der


def max_path_sum(root):
    # Recorremos en postorden sin depender del limite de recursion.
    mejor = float('-inf')
    ganancias = {}
    pila = [(root, False)]
    while pila:
        nodo, visitado = pila.pop()
        if not nodo:
            continue
        if not visitado:
            pila.append((nodo, True))
            pila.append((nodo.der, False))
            pila.append((nodo.izq, False))
        else:
            izq = max(ganancias.get(nodo.izq, 0), 0)
            der = max(ganancias.get(nodo.der, 0), 0)
            mejor = max(mejor, nodo.valor + izq + der)
            ganancias[nodo] = nodo.valor + max(izq, der)
    return mejor


if __name__ == '__main__':
    raiz = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(max_path_sum(raiz))  # 42
