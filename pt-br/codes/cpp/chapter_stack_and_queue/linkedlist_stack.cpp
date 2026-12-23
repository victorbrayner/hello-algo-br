/**
 * File: linkedlist_stack.cpp
 * Created Time: 2022-11-28
 * Author: qualifier1024 (2539244001@qq.com)
 */

#include "../utils/common.hpp"

/* Pilha implementada com lista encadeada */
class LinkedListStack {
  private:
    ListNode *stackTop; // Usar o nó cabeça como topo da pilha
    int stkSize;        // Tamanho da pilha

  public:
    LinkedListStack() {
        stackTop = nullptr;
        stkSize = 0;
    }

    ~LinkedListStack() {
        // Percorrer a lista encadeada e apagar cada nó para liberar a memória
        freeMemoryLinkedList(stackTop);
    }

    /* Obter o tamanho da pilha */
    int size() {
        return stkSize;
    }

    /* Verificar se a pilha está vazia */
    bool isEmpty() {
        return size() == 0;
    }

    /* Empilhar um elemento */
    void push(int num) {
        ListNode *node = new ListNode(num);
        node->next = stackTop;
        stackTop = node;
        stkSize++;
    }

    /* Desempilhar o elemento do topo */
    int pop() {
        int num = top();
        ListNode *tmp = stackTop;
        stackTop = stackTop->next;
        // Liberar a memória alocada
        delete tmp;
        stkSize--;
        return num;
    }

    /* Consultar o elemento do topo */
    int top() {
        if (isEmpty())
            throw out_of_range("A pilha está vazia");
        return stackTop->val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    vector<int> toVector() {
        ListNode *node = stackTop;
        vector<int> res(size());
        for (int i = res.size() - 1; i >= 0; i--) {
            res[i] = node->val;
            node = node->next;
        }
        return res;
    }
};

/* Código de teste */
int main() {
    /* Inicializar a pilha */
    LinkedListStack *stack = new LinkedListStack();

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
