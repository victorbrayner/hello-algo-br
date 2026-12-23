"""
File: linkedlist_stack.py
Created Time: 2022-11-29
Author: Peng Chen (pengchzn@gmail.com)
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from modules import ListNode


class LinkedListStack:
    """Pilha implementada com lista encadeada."""

    def __init__(self):
        """Inicializar a pilha."""
        self._peek: ListNode | None = None
        self._size: int = 0

    def size(self) -> int:
        """Obter o tamanho da pilha."""
        return self._size

    def is_empty(self) -> bool:
        """Verificar se a pilha está vazia."""
        return self._size == 0

    def push(self, val: int):
        """Empilhar um elemento."""
        node = ListNode(val)
        node.next = self._peek
        self._peek = node
        self._size += 1

    def pop(self) -> int:
        """Desempilhar o elemento do topo."""
        num = self.peek()
        self._peek = self._peek.next
        self._size -= 1
        return num

    def peek(self) -> int:
        """Consultar o elemento do topo."""
        if self.is_empty():
            raise IndexError("A pilha está vazia")
        return self._peek.val

    def to_list(self) -> list[int]:
        """Converter em lista para impressão."""
        arr = []
        node = self._peek
        while node:
            arr.append(node.val)
            node = node.next
        arr.reverse()
        return arr


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a pilha
    stack = LinkedListStack()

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
