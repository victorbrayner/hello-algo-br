/**
 * File: stack.cpp
 * Created Time: 2022-11-28
 * Author: qualifier1024 (2539244001@qq.com)
 */

#include "../utils/common.hpp"

/* Código de teste */
int main() {
    /* Inicializar a pilha */
    stack<int> stack;

    /* Empilhar elementos */
    stack.push(1);
    stack.push(3);
    stack.push(2);
    stack.push(5);
    stack.push(4);
    cout << "stack = ";
    printStack(stack);

    /* Consultar o elemento do topo */
    int top = stack.top();
    cout << "Elemento do topo (top) = " << top << endl;

    /* Desempilhar um elemento */
    stack.pop(); // Não retorna valor
    cout << "Elemento desempilhado (pop) = " << top << ", após desempilhar, stack = ";
    printStack(stack);

    /* Obter o tamanho da pilha */
    int size = stack.size();
    cout << "Tamanho da pilha = " << size << endl;

    /* Verificar se a pilha está vazia */
    bool empty = stack.empty();
    cout << "A pilha está vazia = " << empty << endl;

    return 0;
}
