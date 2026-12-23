"""
File: array_stack.py
Created Time: 2022-11-29
Author: Peng Chen (pengchzn@gmail.com)
"""


class ArrayStack:
    """Pilha implementada com vetor."""

    def __init__(self):
        """Inicializar a pilha."""
        self._stack: list[int] = []

    def size(self) -> int:
        """Obter o tamanho da pilha."""
        return len(self._stack)

    def is_empty(self) -> bool:
        """Verificar se a pilha está vazia."""
        return self.size() == 0

    def push(self, item: int):
        """Empilhar um elemento."""
        self._stack.append(item)

    def pop(self) -> int:
        """Desempilhar o elemento do topo."""
        if self.is_empty():
            raise IndexError("A pilha está vazia")
        return self._stack.pop()

    def peek(self) -> int:
        """Consultar o elemento do topo."""
        if self.is_empty():
            raise IndexError("A pilha está vazia")
        return self._stack[-1]

    def to_list(self) -> list[int]:
        """Retornar a lista interna para impressão."""
        return self._stack


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a pilha
    stack = ArrayStack()

    # Empilhar elementos
    stack.push(1)
    stack.push(3)
    stack.push(2)
    stack.push(5)
    stack.push(4)
    print("stack =", stack.to_list())

    # Consultar o elemento do topo
    peek: int = stack.peek()
    print("Elemento do topo (peek) =", peek)

    # Desempilhar um elemento
    pop: int = stack.pop()
    print("Elemento desempilhado (pop) =", pop)
    print("Após desempilhar, stack =", stack.to_list())

    # Obter o tamanho da pilha
    size: int = stack.size()
    print("Tamanho da pilha =", size)

    # Verificar se a pilha está vazia
    is_empty: bool = stack.is_empty()
    print("A pilha está vazia =", is_empty)
