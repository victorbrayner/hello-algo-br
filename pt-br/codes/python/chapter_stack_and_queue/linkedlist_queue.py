"""
File: linkedlist_queue.py
Created Time: 2022-12-01
Author: Peng Chen (pengchzn@gmail.com)
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from modules import ListNode


class LinkedListQueue:
    """Fila implementada com lista encadeada."""

    def __init__(self):
        """Inicializar a fila."""
        self._front: ListNode | None = None  # Nó cabeça (_front)
        self._rear: ListNode | None = None  # Nó cauda (_rear)
        self._size: int = 0

    def size(self) -> int:
        """Obter o tamanho da fila."""
        return self._size

    def is_empty(self) -> bool:
        """Verificar se a fila está vazia."""
        return self._size == 0

    def push(self, num: int):
        """Enfileirar um elemento."""
        # Adicionar um nó com num depois do nó cauda
        node = ListNode(num)
        # Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if self._front is None:
            self._front = node
            self._rear = node
        # Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def pop(self) -> int:
        """Desenfileirar do início."""
        num = self.peek()
        # Remover o nó cabeça
        self._front = self._front.next
        self._size -= 1
        return num

    def peek(self) -> int:
        """Consultar o elemento do início."""
        if self.is_empty():
            raise IndexError("A fila está vazia")
        return self._front.val

    def to_list(self) -> list[int]:
        """Converter em lista para impressão."""
        queue = []
        temp = self._front
        while temp:
            queue.append(temp.val)
            temp = temp.next
        return queue


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila
    queue = LinkedListQueue()

    # Enfileirar elementos
    queue.push(1)
    queue.push(3)
    queue.push(2)
    queue.push(5)
    queue.push(4)
    print("queue =", queue.to_list())

    # Consultar o elemento do início
    peek: int = queue.peek()
    print("Elemento do início (front) =", peek)

    # Desenfileirar um elemento
    pop_front: int = queue.pop()
    print("Elemento desenfileirado (pop) =", pop_front)
    print("Após desenfileirar, queue =", queue.to_list())

    # Obter o tamanho da fila
    size: int = queue.size()
    print("Tamanho da fila =", size)

    # Verificar se a fila está vazia
    is_empty: bool = queue.is_empty()
    print("A fila está vazia =", is_empty)
