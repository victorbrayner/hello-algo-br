"""
File: stack.py
Created Time: 2022-11-29
Author: Peng Chen (pengchzn@gmail.com)
"""

"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a pilha
    # Python não tem classe de pilha nativa; usar list como pilha
    stack: list[int] = []

    # Empilhar elementos
    stack.append(1)
    stack.append(3)
    stack.append(2)
    stack.append(5)
    stack.append(4)
    print("stack =", stack)

    # Consultar o elemento do topo
    peek: int = stack[-1]
    print("Elemento do topo (peek) =", peek)

    # Desempilhar um elemento
    pop: int = stack.pop()
    print("Elemento desempilhado (pop) =", pop)
    print("Após desempilhar, stack =", stack)

    # Obter o tamanho da pilha
    size: int = len(stack)
    print("Tamanho da pilha =", size)

    # Verificar se a pilha está vazia
    is_empty: bool = len(stack) == 0
    print("A pilha está vazia =", is_empty)
