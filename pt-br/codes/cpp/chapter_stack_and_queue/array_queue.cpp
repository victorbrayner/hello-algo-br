/**
 * File: array_queue.cpp
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

#include "../utils/common.hpp"

/* Fila implementada com vetor circular */
class ArrayQueue {
  private:
    int *nums;       // Vetor que armazena os elementos da fila
    int front;       // Índice do elemento do início da fila
    int queSize;     // Tamanho da fila
    int queCapacity; // Capacidade da fila

  public:
    ArrayQueue(int capacity) {
        // Inicializar o vetor
        nums = new int[capacity];
        queCapacity = capacity;
        front = queSize = 0;
    }

    ~ArrayQueue() {
        delete[] nums;
    }

    /* Obter a capacidade da fila */
    int capacity() {
        return queCapacity;
    }

    /* Obter o tamanho da fila */
    int size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    bool isEmpty() {
        return size() == 0;
    }

    /* Enfileirar um elemento */
    void push(int num) {
        if (queSize == queCapacity) {
            cout << "A fila está cheia" << endl;
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        int rear = (front + queSize) % queCapacity;
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    int pop() {
        int num = peek();
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        front = (front + 1) % queCapacity;
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    int peek() {
        if (isEmpty())
            throw out_of_range("A fila está vazia");
        return nums[front];
    }

    /* Retornar os elementos do vetor em um vector */
    vector<int> toVector() {
        // Copiar apenas os elementos que estão na fila
        vector<int> arr(queSize);
        for (int i = 0, j = front; i < queSize; i++, j++) {
            arr[i] = nums[j % queCapacity];
        }
        return arr;
    }
};

/* Código de teste */
int main() {
    /* Inicializar a fila */
    int capacity = 10;
    ArrayQueue *queue = new ArrayQueue(capacity);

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

    /* Testar o vetor circular */
    for (int i = 0; i < 10; i++) {
        queue->push(i);
        queue->pop();
        cout << "Após a rodada " << i << " de enfileirar e desenfileirar, queue = ";
        printVector(queue->toVector());
    }

    // Liberar a memória alocada
    delete queue;

    return 0;
}
