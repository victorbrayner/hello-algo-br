"""
File: array_queue.py
Created Time: 2022-12-01
Author: Peng Chen (pengchzn@gmail.com)
"""


class ArrayQueue:
    """Fila implementada com vetor circular."""

    def __init__(self, size: int):
        """Inicializar a fila."""
        self._nums: list[int] = [0] * size  # Vetor que armazena os elementos da fila
        self._front: int = 0  # Índice do elemento do início da fila
        self._size: int = 0  # Tamanho da fila

    def capacity(self) -> int:
        """Obter a capacidade da fila."""
        return len(self._nums)

    def size(self) -> int:
        """Obter o tamanho da fila."""
        return self._size

    def is_empty(self) -> bool:
        """Verificar se a fila está vazia."""
        return self._size == 0

    def push(self, num: int):
        """Enfileirar um elemento."""
        if self._size == self.capacity():
            raise IndexError("A fila está cheia")
        # Calcular o índice da posição logo após o último elemento da fila
        # Com o resto da divisão, rear volta ao começo do vetor se passar do final
        rear: int = (self._front + self._size) % self.capacity()
        # Adicionar num ao fim da fila
        self._nums[rear] = num
        self._size += 1

    def pop(self) -> int:
        """Desenfileirar do início."""
        num: int = self.peek()
        # Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        self._front = (self._front + 1) % self.capacity()
        self._size -= 1
        return num

    def peek(self) -> int:
        """Consultar o elemento do início."""
        if self.is_empty():
            raise IndexError("A fila está vazia")
        return self._nums[self._front]

    def to_list(self) -> list[int]:
        """Retornar uma lista para impressão."""
        res = [0] * self.size()
        j: int = self._front
        for i in range(self.size()):
            res[i] = self._nums[(j % self.capacity())]
            j += 1
        return res


"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila
    queue = ArrayQueue(10)

    # Enfileirar elementos
    queue.push(1)
    queue.push(3)
    queue.push(2)
    queue.push(5)
    queue.push(4)
    print("queue =", queue.to_list())

    # Consultar o elemento do início
    peek: int = queue.peek()
    print("Elemento do início (peek) =", peek)

    # Desenfileirar um elemento
    pop: int = queue.pop()
    print("Elemento desenfileirado (pop) =", pop)
    print("Após desenfileirar, queue =", queue.to_list())

    # Obter o tamanho da fila
    size: int = queue.size()
    print("Tamanho da fila =", size)

    # Verificar se a fila está vazia
    is_empty: bool = queue.is_empty()
    print("A fila está vazia =", is_empty)

    # Testar o vetor circular
    for i in range(10):
        queue.push(i)
        queue.pop()
        print("Após a rodada", i, "de enfileirar e desenfileirar, queue = ", queue.to_list())
