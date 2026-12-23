"""
File: deque.py
Created Time: 2022-11-29
Author: Peng Chen (pengchzn@gmail.com)
"""

from collections import deque

"""Código de teste"""
if __name__ == "__main__":
    # Inicializar a fila dupla
    deq: deque[int] = deque()

    # Enfileirar elementos
    deq.append(2)  # Enfileirar no fim
    deq.append(5)
    deq.append(4)
    deq.appendleft(3)  # Enfileirar no início
    deq.appendleft(1)
    print("deque =", deq)

    # Consultar os elementos do início e do fim
    front: int = deq[0]  # Elemento do início
    print("Elemento do início (front) =", front)
    rear: int = deq[-1]  # Elemento do fim
    print("Elemento do fim (rear) =", rear)

    # Desenfileirar elementos das duas extremidades
    pop_front: int = deq.popleft()  # Desenfileirar do início
    print("Desenfileirado do início (pop_front) =", pop_front)
    print("Após remover o elemento do início, deque =", deq)
    pop_rear: int = deq.pop()  # Desenfileirar do fim
    print("Desenfileirado do fim (pop_rear) =", pop_rear)
    print("Após remover o elemento do fim, deque =", deq)

    # Obter o tamanho da fila dupla
    size: int = len(deq)
    print("Tamanho da fila dupla =", size)

    # Verificar se a fila dupla está vazia
    is_empty: bool = len(deq) == 0
    print("A fila dupla está vazia =", is_empty)
