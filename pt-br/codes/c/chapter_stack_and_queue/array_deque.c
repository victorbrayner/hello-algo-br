/**
 * File: array_deque.c
 * Created Time: 2023-03-13
 * Author: Gonglja (glj0@outlook.com)
 */

#include "../utils/common.h"

/* Fila dupla implementada com vetor circular */
typedef struct {
    int *nums;       // Vetor que armazena os elementos da fila dupla
    int front;       // Índice do elemento do início da fila
    int queSize;     // Número de elementos na fila dupla
    int queCapacity; // Capacidade da fila dupla
} ArrayDeque;

/* Construtor */
ArrayDeque *newArrayDeque(int capacity) {
    ArrayDeque *deque = (ArrayDeque *)malloc(sizeof(ArrayDeque));
    // Inicializar o vetor
    deque->queCapacity = capacity;
    deque->nums = (int *)malloc(sizeof(int) * deque->queCapacity);
    deque->front = deque->queSize = 0;
    return deque;
}

/* Destrutor */
void delArrayDeque(ArrayDeque *deque) {
    free(deque->nums);
    free(deque);
}

/* Obter a capacidade da fila dupla */
int capacity(ArrayDeque *deque) {
    return deque->queCapacity;
}

/* Obter o tamanho da fila dupla */
int size(ArrayDeque *deque) {
    return deque->queSize;
}

/* Verificar se a fila dupla está vazia */
bool empty(ArrayDeque *deque) {
    return deque->queSize == 0;
}

/* Calcular o índice no vetor circular */
int dequeIndex(ArrayDeque *deque, int i) {
    // Com o resto da divisão, ligar o final do vetor ao começo
    // Quando i passa do final do vetor, volta ao começo
    // Quando i passa do começo do vetor, volta ao final
    return ((i + capacity(deque)) % capacity(deque));
}

/* Enfileirar no início */
void pushFirst(ArrayDeque *deque, int num) {
    if (deque->queSize == capacity(deque)) {
        printf("A fila dupla está cheia\r\n");
        return;
    }
    // Mover o índice do início da fila uma posição para a esquerda
    // Com o resto da divisão, front volta ao final do vetor se passar do começo
    deque->front = dequeIndex(deque, deque->front - 1);
    // Adicionar num ao início da fila
    deque->nums[deque->front] = num;
    deque->queSize++;
}

/* Enfileirar no fim */
void pushLast(ArrayDeque *deque, int num) {
    if (deque->queSize == capacity(deque)) {
        printf("A fila dupla está cheia\r\n");
        return;
    }
    // Calcular o índice da posição logo após o último elemento da fila
    int rear = dequeIndex(deque, deque->front + deque->queSize);
    // Adicionar num ao fim da fila
    deque->nums[rear] = num;
    deque->queSize++;
}

/* Consultar o elemento do início */
int peekFirst(ArrayDeque *deque) {
    // Não é possível consultar um elemento em uma fila dupla vazia
    assert(empty(deque) == 0);
    return deque->nums[deque->front];
}

/* Consultar o elemento do fim */
int peekLast(ArrayDeque *deque) {
    // Não é possível consultar um elemento em uma fila dupla vazia
    assert(empty(deque) == 0);
    int last = dequeIndex(deque, deque->front + deque->queSize - 1);
    return deque->nums[last];
}

/* Desenfileirar do início */
int popFirst(ArrayDeque *deque) {
    int num = peekFirst(deque);
    // Avançar o índice do início da fila em uma posição
    deque->front = dequeIndex(deque, deque->front + 1);
    deque->queSize--;
    return num;
}

/* Desenfileirar do fim */
int popLast(ArrayDeque *deque) {
    int num = peekLast(deque);
    deque->queSize--;
    return num;
}

/* Retornar um vetor para impressão */
int *toArray(ArrayDeque *deque, int *queSize) {
    *queSize = deque->queSize;
    int *res = (int *)calloc(deque->queSize, sizeof(int));
    int j = deque->front;
    for (int i = 0; i < deque->queSize; i++) {
        res[i] = deque->nums[j % deque->queCapacity];
        j++;
    }
    return res;
}

/* Código de teste */
int main() {
    /* Inicializar a fila dupla */
    int capacity = 10;
    int queSize;
    ArrayDeque *deque = newArrayDeque(capacity);
    pushLast(deque, 3);
    pushLast(deque, 2);
    pushLast(deque, 5);
    printf("deque = ");
    printArray(toArray(deque, &queSize), queSize);

    /* Consultar os elementos do início e do fim */
    int peekFirstNum = peekFirst(deque);
    printf("Elemento do início (peekFirst) = %d\r\n", peekFirstNum);
    int peekLastNum = peekLast(deque);
    printf("Elemento do fim (peekLast) = %d\r\n", peekLastNum);

    /* Enfileirar elementos */
    pushLast(deque, 4);
    printf("Após enfileirar 4 no fim, deque = ");
    printArray(toArray(deque, &queSize), queSize);
    pushFirst(deque, 1);
    printf("Após enfileirar 1 no início, deque = ");
    printArray(toArray(deque, &queSize), queSize);

    /* Desenfileirar elementos das duas extremidades */
    int popLastNum = popLast(deque);
    printf("Desenfileirado do fim = %d, após a remoção, deque = ", popLastNum);
    printArray(toArray(deque, &queSize), queSize);
    int popFirstNum = popFirst(deque);
    printf("Desenfileirado do início = %d, após a remoção, deque = ", popFirstNum);
    printArray(toArray(deque, &queSize), queSize);

    /* Obter o tamanho da fila dupla */
    int dequeSize = size(deque);
    printf("Tamanho da fila dupla = %d\r\n", dequeSize);

    /* Verificar se a fila dupla está vazia */
    bool isEmpty = empty(deque);
    printf("A fila dupla está vazia = %s\r\n", isEmpty ? "true" : "false");

    // Liberar a memória alocada
    delArrayDeque(deque);

    return 0;
}