/**
 * File: array_stack.cpp
 * Created Time: 2022-11-28
 * Author: qualifier1024 (2539244001@qq.com)
 */

#include "../utils/common.hpp"

/* Pilha implementada com vetor */
class ArrayStack {
  private:
    vector<int> stack;

  public:
    /* Obter o tamanho da pilha */
    int size() {
        return stack.size();
    }

    /* Verificar se a pilha está vazia */
    bool isEmpty() {
        return stack.size() == 0;
    }

    /* Empilhar um elemento */
    void push(int num) {
        stack.push_back(num);
    }

    /* Desempilhar o elemento do topo */
    int pop() {
        int num = top();
        stack.pop_back();
        return num;
    }

    /* Consultar o elemento do topo */
    int top() {
        if (isEmpty())
            throw out_of_range("A pilha está vazia");
        return stack.back();
    }

    /* Retornar uma cópia do vector interno */
    vector<int> toVector() {
        return stack;
    }
};

/* Código de teste */
int main() {
    /* Inicializar a pilha */
    ArrayStack *stack = new ArrayStack();

    /* Empilhar elementos */
    stack->push(1);
    stack->push(3);
    stack->push(2);
    stack->push(5);
    stack->push(4);
    cout << "stack = ";
    printVector(stack->toVector());

    /* Consultar o elemento do topo */
    int top = stack->top();
    cout << "Elemento do topo (top) = " << top << endl;

    /* Desempilhar um elemento */
    top = stack->pop();
    cout << "Elemento desempilhado (pop) = " << top << ", após desempilhar, stack = ";
    printVector(stack->toVector());

    /* Obter o tamanho da pilha */
    int size = stack->size();
    cout << "Tamanho da pilha = " << size << endl;

    /* Verificar se a pilha está vazia */
    bool empty = stack->isEmpty();
    cout << "A pilha está vazia = " << empty << endl;

    // Liberar a memória alocada
    delete stack;

    return 0;
}
