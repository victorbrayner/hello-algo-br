/**
 * File: queue.cpp
 * Created Time: 2022-11-28
 * Author: qualifier1024 (2539244001@qq.com)
 */

#include "../utils/common.hpp"

/* Código de teste */
int main() {
    /* Inicializar a fila */
    queue<int> queue;

    /* Enfileirar elementos */
    queue.push(1);
    queue.push(3);
    queue.push(2);
    queue.push(5);
    queue.push(4);
    cout << "queue = ";
    printQueue(queue);

    /* Consultar o elemento do início */
    int front = queue.front();
    cout << "Elemento do início (front) = " << front << endl;

    /* Desenfileirar um elemento */
    queue.pop();
    cout << "Elemento desenfileirado (front) = " << front << ", após desenfileirar, queue = ";
    printQueue(queue);

    /* Obter o tamanho da fila */
    int size = queue.size();
    cout << "Tamanho da fila = " << size << endl;

    /* Verificar se a fila está vazia */
    bool empty = queue.empty();
    cout << "A fila está vazia = " << empty << endl;

    return 0;
}
