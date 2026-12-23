"""
File: queue.py
Created Time: 2022-11-29
Author: Peng Chen (pengchzn@gmail.com)
"""

from collections import deque

"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila
    # Em Python, a classe de fila dupla deque é normalmente usada como fila
    # queue.Queue() é uma classe própria de fila, mas pouco prática aqui
    que: deque[int] = deque()

    # Enfileirar elementos
    que.append(1)
    que.append(3)
    que.append(2)
    que.append(5)
    que.append(4)
    print("que =", que)

    # Consultar o elemento do início
    front: int = que[0]
    print("Elemento do início (front) =", front)

    # Desenfileirar um elemento
    pop: int = que.popleft()
    print("Elemento desenfileirado (pop) =", pop)
    print("Após desenfileirar, que =", que)

    # Obter o tamanho da fila
    size: int = len(que)
    print("Tamanho da fila =", size)

    # Verificar se a fila está vazia
    is_empty: bool = len(que) == 0
    print("A fila está vazia =", is_empty)
