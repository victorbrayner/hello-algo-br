/**
 * File: linkedlist_queue.cpp
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

#include "../utils/common.hpp"

/* Fila implementada com lista encadeada */
class LinkedListQueue {
  private:
    ListNode *front, *rear; // front aponta para o nó cabeça e rear, para o nó cauda
    int queSize;

  public:
    LinkedListQueue() {
        front = nullptr;
        rear = nullptr;
        queSize = 0;
    }

    ~LinkedListQueue() {
        // Percorrer a lista encadeada e apagar cada nó para liberar a memória
        freeMemoryLinkedList(front);
    }

    /* Obter o tamanho da fila */
    int size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    bool isEmpty() {
        return queSize == 0;
    }

    /* Enfileirar um elemento */
    void push(int num) {
        // Adicionar um nó com num depois do nó cauda
        ListNode *node = new ListNode(num);
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if (front == nullptr) {
            front = node;
            rear = node;
        }
        // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        else {
            rear->next = node;
            rear = node;
        }
        queSize++;
    }

    /* Desenfileirar do início */
    int pop() {
        int num = peek();
        // Remover o nó cabeça
        ListNode *tmp = front;
        front = front->next;
        // Liberar a memória alocada
        delete tmp;
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    int peek() {
        if (size() == 0)
            throw out_of_range("A fila está vazia");
        return front->val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    vector<int> toVector() {
        ListNode *node = front;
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
    /* Inicializar a fila */
    LinkedListQueue *queue = new LinkedListQueue();

    /* Enfileirar elementos */
    queue->push(1);
    queue->push(3);
    queue->push(2);
    queue->push(5);
    queue->push(4);
    cout << "queue = ";
    printVector(queue->toVector());

    /* Consultar o elemento do início */
    int peek = queue->peek();
    cout << "Elemento do início (peek) = " << peek << endl;

    /* Desenfileirar um elemento */
    peek = queue->pop();
    cout << "Elemento desenfileirado (pop) = " << peek << ", após desenfileirar, queue = ";
    printVector(queue->toVector());

    /* Obter o tamanho da fila */
    int size = queue->size();
    cout << "Tamanho da fila = " << size << endl;

    /* Verificar se a fila está vazia */
    bool empty = queue->isEmpty();
    cout << "A fila está vazia = " << empty << endl;

    // Liberar a memória alocada
    delete queue;

    return 0;
}
