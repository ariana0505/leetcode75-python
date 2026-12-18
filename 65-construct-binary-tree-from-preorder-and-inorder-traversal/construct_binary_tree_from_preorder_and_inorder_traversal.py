class treeNode:
    def __init__(self, val, izq=None, der=None):
        self.val = val
        self.izq = izq
        self.der = der


def builTree(preorder, inorder):
    if not preorder:
        return None
    raiz = treeNode(preorder[0])
    pila = [raiz]
    indice = 0
    for valor in preorder[1:]:
        nodo = pila[-1]
        if nodo.val != inorder[indice]:
            nodo.izq = treeNode(valor)
            pila.append(nodo.izq)
        else:
            while pila and pila[-1].val == inorder[indice]:
                nodo = pila.pop()
                indice += 1
            nodo.der = treeNode(valor)
            pila.append(nodo.der)
    return raiz


if __name__ == '__main__':
    raiz = builTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    print(raiz.val, raiz.izq.val, raiz.der.val)  # 3 9 20
