/**
 * File: linkedlist_queue.c
 * Created Time: 2023-03-13
 * Author: Gonglja (glj0@outlook.com)
 */

#include "../utils/common.h"

/* Fila implementada com lista encadeada */
typedef struct {
    ListNode *front, *rear;
    int queSize;
} LinkedListQueue;

/* Construtor */
LinkedListQueue *newLinkedListQueue() {
    LinkedListQueue *queue = (LinkedListQueue *)malloc(sizeof(LinkedListQueue));
    queue->front = NULL;
    queue->rear = NULL;
    queue->queSize = 0;
    return queue;
}

/* Destrutor */
void delLinkedListQueue(LinkedListQueue *queue) {
    // Liberar todos os nós
    while (queue->front != NULL) {
        ListNode *tmp = queue->front;
        queue->front = queue->front->next;
        free(tmp);
    }
    // Liberar a estrutura da fila
    free(queue);
}

/* Obter o tamanho da fila */
int size(LinkedListQueue *queue) {
    return queue->queSize;
}

/* Verificar se a fila está vazia */
bool empty(LinkedListQueue *queue) {
    return (size(queue) == 0);
}

/* Enfileirar um elemento */
void push(LinkedListQueue *queue, int num) {
    // Adicionar node depois do nó cauda
    ListNode *node = newListNode(num);
    // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
    if (queue->front == NULL) {
        queue->front = node;
        queue->rear = node;
    }
    // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
    else {
        queue->rear->next = node;
        queue->rear = node;
    }
    queue->queSize++;
}

/* Consultar o elemento do início */
int peek(LinkedListQueue *queue) {
    assert(size(queue) && queue->front);
    return queue->front->val;
}

/* Desenfileirar do início */
int pop(LinkedListQueue *queue) {
    int num = peek(queue);
    ListNode *tmp = queue->front;
    queue->front = queue->front->next;
    free(tmp);
    queue->queSize--;
    return num;
}

/* Imprimir a fila */
void printLinkedListQueue(LinkedListQueue *queue) {
    int *arr = malloc(sizeof(int) * queue->queSize);
    // Copiar os valores da lista encadeada para um vetor
    int i;
    ListNode *node;
    for (i = 0, node = queue->front; i < queue->queSize; i++) {
        arr[i] = node->val;
        node = node->next;
    }
    printArray(arr, queue->queSize);
    free(arr);
}

/* Código de teste */
int main() {
    /* Inicializar a fila */
    LinkedListQueue *queue = newLinkedListQueue();

    /* Enfileirar elementos */
    push(queue, 1);
    push(queue, 3);
    push(queue, 2);
    push(queue, 5);
    push(queue, 4);
    printf("queue = ");
    printLinkedListQueue(queue);

    /* Consultar o elemento do início */
    int peekNum = peek(queue);
    printf("Elemento do início (peek) = %d\r\n", peekNum);

    /* Desenfileirar um elemento */
    peekNum = pop(queue);
    printf("Elemento desenfileirado (pop) = %d, após desenfileirar, queue = ", peekNum);
    printLinkedListQueue(queue);

    /* Obter o tamanho da fila */
    int queueSize = size(queue);
    printf("Tamanho da fila = %d\r\n", queueSize);

    /* Verificar se a fila está vazia */
    bool isEmpty = empty(queue);
    printf("A fila está vazia = %s\r\n", isEmpty ? "true" : "false");

    // Liberar a memória alocada
    delLinkedListQueue(queue);

    return 0;
}
