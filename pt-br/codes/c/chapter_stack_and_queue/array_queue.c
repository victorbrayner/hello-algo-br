/**
 * File: array_queue.c
 * Created Time: 2023-01-28
 * Author: Zero (glj0@outlook.com)
 */

#include "../utils/common.h"

/* Fila implementada com vetor circular */
typedef struct {
    int *nums;       // Vetor que armazena os elementos da fila
    int front;       // Índice do elemento do início da fila
    int queSize;     // Número atual de elementos na fila
    int queCapacity; // Capacidade da fila
} ArrayQueue;

/* Construtor */
ArrayQueue *newArrayQueue(int capacity) {
    ArrayQueue *queue = (ArrayQueue *)malloc(sizeof(ArrayQueue));
    // Inicializar o vetor
    queue->queCapacity = capacity;
    queue->nums = (int *)malloc(sizeof(int) * queue->queCapacity);
    queue->front = queue->queSize = 0;
    return queue;
}

/* Destrutor */
void delArrayQueue(ArrayQueue *queue) {
    free(queue->nums);
    free(queue);
}

/* Obter a capacidade da fila */
int capacity(ArrayQueue *queue) {
    return queue->queCapacity;
}

/* Obter o tamanho da fila */
int size(ArrayQueue *queue) {
    return queue->queSize;
}

/* Verificar se a fila está vazia */
bool empty(ArrayQueue *queue) {
    return queue->queSize == 0;
}

/* Consultar o elemento do início */
int peek(ArrayQueue *queue) {
    assert(size(queue) != 0);
    return queue->nums[queue->front];
}

/* Enfileirar um elemento */
void push(ArrayQueue *queue, int num) {
    if (size(queue) == capacity(queue)) {
        printf("A fila está cheia\r\n");
        return;
    }
    // Calcular o índice da posição logo após o último elemento da fila
    // Com o resto da divisão, rear volta ao começo do vetor se passar do final
    int rear = (queue->front + queue->queSize) % queue->queCapacity;
    // Adicionar num ao fim da fila
    queue->nums[rear] = num;
    queue->queSize++;
}

/* Desenfileirar do início */
int pop(ArrayQueue *queue) {
    int num = peek(queue);
    // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
    queue->front = (queue->front + 1) % queue->queCapacity;
    queue->queSize--;
    return num;
}

/* Retornar um vetor para impressão */
int *toArray(ArrayQueue *queue, int *queSize) {
    *queSize = queue->queSize;
    int *res = (int *)calloc(queue->queSize, sizeof(int));
    int j = queue->front;
    for (int i = 0; i < queue->queSize; i++) {
        res[i] = queue->nums[j % queue->queCapacity];
        j++;
    }
    return res;
}

/* Código de teste */
int main() {
    /* Inicializar a fila */
    int capacity = 10;
    int queSize;
    ArrayQueue *queue = newArrayQueue(capacity);

    /* Enfileirar elementos */
    push(queue, 1);
    push(queue, 3);
    push(queue, 2);
    push(queue, 5);
    push(queue, 4);
    printf("queue = ");
    printArray(toArray(queue, &queSize), queSize);

    /* Consultar o elemento do início */
    int peekNum = peek(queue);
    printf("Elemento do início (peek) = %d\r\n", peekNum);

    /* Desenfileirar um elemento */
    peekNum = pop(queue);
    printf("Elemento desenfileirado (pop) = %d, após desenfileirar, queue = ", peekNum);
    printArray(toArray(queue, &queSize), queSize);

    /* Obter o tamanho da fila */
    int queueSize = size(queue);
    printf("Tamanho da fila = %d\r\n", queueSize);

    /* Verificar se a fila está vazia */
    bool isEmpty = empty(queue);
    printf("A fila está vazia = %s\r\n", isEmpty ? "true" : "false");

    /* Testar o vetor circular */
    for (int i = 0; i < 10; i++) {
        push(queue, i);
        pop(queue);
        printf("Após a rodada de enfileirar e desenfileirar nº %d, queue = ", i);
        printArray(toArray(queue, &queSize), queSize);
    }

    // Liberar a memória alocada
    delArrayQueue(queue);

    return 0;
}