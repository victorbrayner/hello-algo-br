"""
File: linkedlist_deque.py
Created Time: 2023-03-01
Author: krahets (krahets@163.com)
"""


class ListNode:
    """Nó da lista duplamente encadeada."""

    def __init__(self, val: int):
        """Inicializar o nó."""
        self.val: int = val
        self.next: ListNode | None = None  # Referência ao próximo nó
        self.prev: ListNode | None = None  # Referência ao nó anterior


class LinkedListDeque:
    """Fila dupla implementada com lista duplamente encadeada."""

    def __init__(self):
        """Inicializar a fila dupla."""
        self._front: ListNode | None = None  # Nó cabeça (_front)
        self._rear: ListNode | None = None  # Nó cauda (_rear)
        self._size: int = 0  # Tamanho da fila dupla

    def size(self) -> int:
        """Obter o tamanho da fila dupla."""
        return self._size

    def is_empty(self) -> bool:
        """Verificar se a fila dupla está vazia."""
        return self._size == 0

    def push(self, num: int, is_front: bool):
        """Enfileirar em qualquer das extremidades."""
        node = ListNode(num)
        # Se a lista encadeada estiver vazia, fazer _front e _rear apontarem para node
        if self.is_empty():
            self._front = self._rear = node
        # Enfileirar no início
        elif is_front:
            # Adicionar node ao início da lista encadeada
            self._front.prev = node
            node.next = self._front
            self._front = node  # Atualizar o nó cabeça
        # Enfileirar no fim
        else:
            # Adicionar node ao final da lista encadeada
            self._rear.next = node
            node.prev = self._rear
            self._rear = node  # Atualizar o nó cauda
        self._size += 1  # Atualizar o tamanho da fila dupla

    def push_first(self, num: int):
        """Enfileirar no início."""
        self.push(num, True)

    def push_last(self, num: int):
        """Enfileirar no fim."""
        self.push(num, False)

    def pop(self, is_front: bool) -> int:
        """Desenfileirar de qualquer das extremidades."""
        if self.is_empty():
            raise IndexError("A fila dupla está vazia")
        # Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if self._size == 1:
            val: int = self._front.val
            self._front = None
            self._rear = None
        # Desenfileirar do início
        elif is_front:
            val: int = self._front.val  # Guardar o valor do nó cabeça
            # Remover o nó cabeça
            fnext: ListNode | None = self._front.next
            fnext.prev = None
            self._front.next = None
            self._front = fnext  # Atualizar o nó cabeça
        # Desenfileirar do fim
        else:
            val: int = self._rear.val  # Guardar o valor do nó cauda
            # Remover o nó cauda
            rprev: ListNode | None = self._rear.prev
            rprev.next = None
            self._rear.prev = None
            self._rear = rprev  # Atualizar o nó cauda
        self._size -= 1  # Atualizar o tamanho da fila dupla
        return val

    def pop_first(self) -> int:
        """Desenfileirar do início."""
        return self.pop(True)

    def pop_last(self) -> int:
        """Desenfileirar do fim."""
        return self.pop(False)

    def peek_first(self) -> int:
        """Consultar o elemento do início."""
        if self.is_empty():
            raise IndexError("A fila dupla está vazia")
        return self._front.val

    def peek_last(self) -> int:
        """Consultar o elemento do fim."""
        if self.is_empty():
            raise IndexError("A fila dupla está vazia")
        return self._rear.val

    def to_array(self) -> list[int]:
        """Retornar uma lista para impressão."""
        node = self._front
        res = [0] * self.size()
        for i in range(self.size()):
            res[i] = node.val
            node = node.next
        return res


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila dupla
    deque = LinkedListDeque()
    deque.push_last(3)
    deque.push_last(2)
    deque.push_last(5)
    print("deque =", deque.to_array())

    # Consultar os elementos do início e do fim
    peek_first: int = deque.peek_first()
    print("Elemento do início (peek_first) =", peek_first)
    peek_last: int = deque.peek_last()
    print("Elemento do fim (peek_last) =", peek_last)

    # Enfileirar elementos
    deque.push_last(4)
    print("Após enfileirar 4 no fim, deque =", deque.to_array())
    deque.push_first(1)
    print("Após enfileirar 1 no início, deque =", deque.to_array())

    # Desenfileirar elementos das duas extremidades
    pop_last: int = deque.pop_last()
    print("Desenfileirado do fim =", pop_last, "| após a remoção, deque =", deque.to_array())
    pop_first: int = deque.pop_first()
    print("Desenfileirado do início =", pop_first, "| após a remoção, deque =", deque.to_array())

    # Obter o tamanho da fila dupla
    size: int = deque.size()
    print("Tamanho da fila dupla =", size)

    # Verificar se a fila dupla está vazia
    is_empty: bool = deque.is_empty()
    print("A fila dupla está vazia =", is_empty)
