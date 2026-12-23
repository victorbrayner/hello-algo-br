/**
 * File: deque.cpp
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

#include "../utils/common.hpp"

/* Código de teste */
int main() {
    /* Inicializar a fila dupla */
    deque<int> deque;

    /* Enfileirar elementos */
    deque.push_back(2);
    deque.push_back(5);
    deque.push_back(4);
    deque.push_front(3);
    deque.push_front(1);
    cout << "deque = ";
    printDeque(deque);

    /* Consultar os elementos do início e do fim */
    int front = deque.front();
    cout << "Elemento do início (front) = " << front << endl;
    int back = deque.back();
    cout << "Elemento do fim (back) = " << back << endl;

    /* Desenfileirar elementos das duas extremidades */
    deque.pop_front();
    cout << "Desenfileirado do início (popFront) = " << front << ", após a remoção, deque = ";
    printDeque(deque);
    deque.pop_back();
    cout << "Desenfileirado do fim (popLast) = " << back << ", após a remoção, deque = ";
    printDeque(deque);

    /* Obter o tamanho da fila dupla */
    int size = deque.size();
    cout << "Tamanho da fila dupla = " << size << endl;

    /* Verificar se a fila dupla está vazia */
    bool empty = deque.empty();
    cout << "A fila dupla está vazia = " << empty << endl;

    return 0;
}
