"""
File: array_deque.py
Created Time: 2023-03-01
Author: krahets (krahets@163.com)
"""


class ArrayDeque:
    """Fila dupla implementada com vetor circular."""

    def __init__(self, capacity: int):
        """Inicializar a fila dupla."""
        self._nums: list[int] = [0] * capacity
        self._front: int = 0
        self._size: int = 0

    def capacity(self) -> int:
        """Obter a capacidade da fila dupla."""
        return len(self._nums)

    def size(self) -> int:
        """Obter o tamanho da fila dupla."""
        return self._size

    def is_empty(self) -> bool:
        """Verificar se a fila dupla está vazia."""
        return self._size == 0

    def index(self, i: int) -> int:
        """Calcular o índice no vetor circular."""
        # Com o resto da divisão, ligar o final do vetor ao começo
        # Quando i passa do final do vetor, volta ao começo
        # Quando i passa do começo do vetor, volta ao final
        return (i + self.capacity()) % self.capacity()

    def push_first(self, num: int):
        """Enfileirar no início."""
        if self._size == self.capacity():
            print("A fila dupla está cheia")
            return
        # Mover o índice do início da fila uma posição para a esquerda
        # Com o resto da divisão, front volta ao final do vetor se passar do começo
        self._front = self.index(self._front - 1)
        # Adicionar num ao início da fila
        self._nums[self._front] = num
        self._size += 1

    def push_last(self, num: int):
        """Enfileirar no fim."""
        if self._size == self.capacity():
            print("A fila dupla está cheia")
            return
        # Calcular o índice da posição logo após o último elemento da fila
        rear = self.index(self._front + self._size)
        # Adicionar num ao fim da fila
        self._nums[rear] = num
        self._size += 1

    def pop_first(self) -> int:
        """Desenfileirar do início."""
        num = self.peek_first()
        # Avançar o índice do início da fila em uma posição
        self._front = self.index(self._front + 1)
        self._size -= 1
        return num

    def pop_last(self) -> int:
        """Desenfileirar do fim."""
        num = self.peek_last()
        self._size -= 1
        return num

    def peek_first(self) -> int:
        """Consultar o elemento do início."""
        if self.is_empty():
            raise IndexError("A fila dupla está vazia")
        return self._nums[self._front]

    def peek_last(self) -> int:
        """Consultar o elemento do fim."""
        if self.is_empty():
            raise IndexError("A fila dupla está vazia")
        # Calcular o índice do último elemento da fila
        last = self.index(self._front + self._size - 1)
        return self._nums[last]

    def to_array(self) -> list[int]:
        """Retornar uma lista para impressão."""
        # Copiar apenas os elementos que estão na fila dupla
        res = []
        for i in range(self._size):
            res.append(self._nums[self.index(self._front + i)])
        return res


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila dupla
    deque = ArrayDeque(10)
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
