/**
 * File: linkedlist_deque.cpp
 * Created Time: 2023-03-02
 * Author: krahets (krahets@163.com)
 */

#include "../utils/common.hpp"

/* Nó da lista duplamente encadeada */
struct DoublyListNode {
    int val;              // Valor do nó
    DoublyListNode *next; // Ponteiro para o próximo nó
    DoublyListNode *prev; // Ponteiro para o nó anterior
    DoublyListNode(int val) : val(val), prev(nullptr), next(nullptr) {
    }
};

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
  private:
    DoublyListNode *front, *rear; // front aponta para o nó cabeça e rear, para o nó cauda
    int queSize = 0;              // Tamanho da fila dupla

  public:
    /* Construtor */
    LinkedListDeque() : front(nullptr), rear(nullptr) {
    }

    /* Destrutor */
    ~LinkedListDeque() {
        // Percorrer a lista encadeada e apagar cada nó para liberar a memória
        DoublyListNode *pre, *cur = front;
        while (cur != nullptr) {
            pre = cur;
            cur = cur->next;
            delete pre;
        }
    }

    /* Obter o tamanho da fila dupla */
    int size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    bool isEmpty() {
        return size() == 0;
    }

    /* Enfileirar em qualquer das extremidades */
    void push(int num, bool isFront) {
        DoublyListNode *node = new DoublyListNode(num);
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (isEmpty())
            front = rear = node;
        // Enfileirar no início
        else if (isFront) {
            // Adicionar node ao início da lista encadeada
            front->prev = node;
            node->next = front;
            front = node; // Atualizar o nó cabeça
        // Enfileirar no fim
        } else {
            // Adicionar node ao final da lista encadeada
            rear->next = node;
            node->prev = rear;
            rear = node; // Atualizar o nó cauda
        }
        queSize++; // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    void pushFirst(int num) {
        push(num, true);
    }

    /* Enfileirar no fim */
    void pushLast(int num) {
        push(num, false);
    }

    /* Desenfileirar de qualquer das extremidades */
    int pop(bool isFront) {
        if (isEmpty())
            throw out_of_range("A fila está vazia");
        int val;
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (queSize == 1) {
            val = front->val;
            delete front; // Ambos apontam para o mesmo nó, então liberar uma única vez
            front = nullptr;
            rear = nullptr;
        }
        // Desenfileirar do início
        else if (isFront) {
            val = front->val; // Guardar o valor do nó cabeça
            // Remover o nó cabeça
            DoublyListNode *fNext = front->next;
            fNext->prev = nullptr;
            front->next = nullptr;
            delete front;
            front = fNext; // Atualizar o nó cabeça
        // Desenfileirar do fim
        } else {
            val = rear->val; // Guardar o valor do nó cauda
            // Remover o nó cauda
            DoublyListNode *rPrev = rear->prev;
            rPrev->next = nullptr;
            rear->prev = nullptr;
            delete rear;
            rear = rPrev; // Atualizar o nó cauda
        }
        queSize--; // Atualizar o tamanho da fila dupla
        return val;
    }

    /* Desenfileirar do início */
    int popFirst() {
        return pop(true);
    }

    /* Desenfileirar do fim */
    int popLast() {
        return pop(false);
    }

    /* Consultar o elemento do início */
    int peekFirst() {
        if (isEmpty())
            throw out_of_range("A fila dupla está vazia");
        return front->val;
    }

    /* Consultar o elemento do fim */
    int peekLast() {
        if (isEmpty())
            throw out_of_range("A fila dupla está vazia");
        return rear->val;
    }

    /* Retornar um vetor para impressão */
    vector<int> toVector() {
        DoublyListNode *node = front;
        vector<int> res(size());
        for (int i = 0; i < res.size(); i++) {
            res[i] = node->val;
            node = node->next;
        }
        return res;
    }
};

/* Código de teste */
int main() {
    /* Inicializar a fila dupla */
    LinkedListDeque *deque = new LinkedListDeque();
    deque->pushLast(3);
    deque->pushLast(2);
    deque->pushLast(5);
    cout << "deque = ";
    printVector(deque->toVector());

    /* Consultar os elementos do início e do fim */
    int peekFirst = deque->peekFirst();
    cout << "Elemento do início (peekFirst) = " << peekFirst << endl;
    int peekLast = deque->peekLast();
    cout << "Elemento do fim (peekLast) = " << peekLast << endl;

    /* Enfileirar elementos */
    deque->pushLast(4);
    cout << "Após enfileirar 4 no fim, deque = ";
    printVector(deque->toVector());
    deque->pushFirst(1);
    cout << "Após enfileirar 1 no início, deque = ";
    printVector(deque->toVector());

    /* Desenfileirar elementos das duas extremidades */
    int popLast = deque->popLast();
    cout << "Desenfileirado do fim = " << popLast << ", após a remoção, deque = ";
    printVector(deque->toVector());
    int popFirst = deque->popFirst();
    cout << "Desenfileirado do início = " << popFirst << ", após a remoção, deque = ";
    printVector(deque->toVector());

    /* Obter o tamanho da fila dupla */
    int size = deque->size();
    cout << "Tamanho da fila dupla = " << size << endl;

    /* Verificar se a fila dupla está vazia */
    bool isEmpty = deque->isEmpty();
    cout << "A fila dupla está vazia = " << boolalpha << isEmpty << endl;

    // Liberar a memória alocada
    delete deque;

    return 0;
}
