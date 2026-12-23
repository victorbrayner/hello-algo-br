/**
 * File: array_deque.cpp
 * Created Time: 2023-03-02
 * Author: krahets (krahets@163.com)
 */

#include "../utils/common.hpp"

/* Fila dupla implementada com vetor circular */
class ArrayDeque {
  private:
    vector<int> nums; // Vetor que armazena os elementos da fila dupla
    int front;        // Índice do elemento do início da fila
    int queSize;      // Tamanho da fila dupla

  public:
    /* Construtor */
    ArrayDeque(int capacity) {
        nums.resize(capacity);
        front = queSize = 0;
    }

    /* Obter a capacidade da fila dupla */
    int capacity() {
        return nums.size();
    }

    /* Obter o tamanho da fila dupla */
    int size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    bool isEmpty() {
        return queSize == 0;
    }

    /* Calcular o índice no vetor circular */
    int index(int i) {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        return (i + capacity()) % capacity();
    }

    /* Enfileirar no início */
    void pushFirst(int num) {
        if (queSize == capacity()) {
            cout << "A fila dupla está cheia" << endl;
            return;
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        front = index(front - 1);
        // Adicionar num ao início da fila
        nums[front] = num;
        queSize++;
    }

    /* Enfileirar no fim */
    void pushLast(int num) {
        if (queSize == capacity()) {
            cout << "A fila dupla está cheia" << endl;
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        int rear = index(front + queSize);
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    int popFirst() {
        int num = peekFirst();
        // Avançar o índice do início da fila em uma posição
        front = index(front + 1);
        queSize--;
        return num;
    }

    /* Desenfileirar do fim */
    int popLast() {
        int num = peekLast();
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    int peekFirst() {
        if (isEmpty())
            throw out_of_range("A fila dupla está vazia");
        return nums[front];
    }

    /* Consultar o elemento do fim */
    int peekLast() {
        if (isEmpty())
            throw out_of_range("A fila dupla está vazia");
        // Calcular o índice do último elemento da fila
        int last = index(front + queSize - 1);
        return nums[last];
    }

    /* Retornar um vetor para impressão */
    vector<int> toVector() {
        // Copiar apenas os elementos que estão na fila dupla
        vector<int> res(queSize);
        for (int i = 0, j = front; i < queSize; i++, j++) {
            res[i] = nums[index(j)];
        }
        return res;
    }
};

/* Código de teste */
int main() {
    /* Inicializar a fila dupla */
    ArrayDeque *deque = new ArrayDeque(10);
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
    return 0;
}
