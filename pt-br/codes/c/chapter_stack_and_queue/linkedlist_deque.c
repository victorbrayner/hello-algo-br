/**
 * File: linkedlist_deque.c
 * Created Time: 2023-03-13
 * Author: Gonglja (glj0@outlook.com)
 */

#include "../utils/common.h"

/* Nó da lista duplamente encadeada */
typedef struct DoublyListNode {
    int val;                     // Valor do nó
    struct DoublyListNode *next; // Próximo nó
    struct DoublyListNode *prev; // Nó anterior
} DoublyListNode;

/* Construtor */
DoublyListNode *newDoublyListNode(int num) {
    DoublyListNode *new = (DoublyListNode *)malloc(sizeof(DoublyListNode));
    new->val = num;
    new->next = NULL;
    new->prev = NULL;
    return new;
}

/* Destrutor */
void delDoublyListNode(DoublyListNode *node) {
    free(node);
}

/* Fila dupla implementada com lista duplamente encadeada */
typedef struct {
    DoublyListNode *front, *rear; // front aponta para o nó cabeça e rear, para o nó cauda
    int queSize;                  // Tamanho da fila dupla
} LinkedListDeque;

/* Construtor */
LinkedListDeque *newLinkedListDeque() {
    LinkedListDeque *deque = (LinkedListDeque *)malloc(sizeof(LinkedListDeque));
    deque->front = NULL;
    deque->rear = NULL;
    deque->queSize = 0;
    return deque;
}

/* Destrutor */
void delLinkedListdeque(LinkedListDeque *deque) {
    // Liberar todos os nós
    for (int i = 0; i < deque->queSize && deque->front != NULL; i++) {
        DoublyListNode *tmp = deque->front;
        deque->front = deque->front->next;
        free(tmp);
    }
    // Liberar a estrutura da fila dupla
    free(deque);
}

/* Obter o tamanho da fila dupla */
int size(LinkedListDeque *deque) {
    return deque->queSize;
}

/* Verificar se a fila dupla está vazia */
bool empty(LinkedListDeque *deque) {
    return (size(deque) == 0);
}

/* Enfileirar um elemento */
void push(LinkedListDeque *deque, int num, bool isFront) {
    DoublyListNode *node = newDoublyListNode(num);
    // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
    if (empty(deque)) {
        deque->front = deque->rear = node;
    }
    // Enfileirar no início
    else if (isFront) {
        // Adicionar node ao início da lista encadeada
        deque->front->prev = node;
        node->next = deque->front;
        deque->front = node; // Atualizar o nó cabeça
    }
    // Enfileirar no fim
    else {
        // Adicionar node ao final da lista encadeada
        deque->rear->next = node;
        node->prev = deque->rear;
        deque->rear = node;
    }
    deque->queSize++; // Atualizar o tamanho da fila dupla
}

/* Enfileirar no início */
void pushFirst(LinkedListDeque *deque, int num) {
    push(deque, num, true);
}

/* Enfileirar no fim */
void pushLast(LinkedListDeque *deque, int num) {
    push(deque, num, false);
}

/* Consultar o elemento do início */
int peekFirst(LinkedListDeque *deque) {
    assert(size(deque) && deque->front);
    return deque->front->val;
}

/* Consultar o elemento do fim */
int peekLast(LinkedListDeque *deque) {
    assert(size(deque) && deque->rear);
    return deque->rear->val;
}

/* Desenfileirar de qualquer das extremidades */
int pop(LinkedListDeque *deque, bool isFront) {
    if (empty(deque))
        return -1;
    int val;
    // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
    if (deque->queSize == 1) {
        val = deque->front->val;
        delDoublyListNode(deque->front); // Ambos apontam para o mesmo nó, então liberar uma única vez
        deque->front = NULL;
        deque->rear = NULL;
    }
    // Desenfileirar do início
    else if (isFront) {
        val = peekFirst(deque); // Guardar o valor do nó cabeça
        DoublyListNode *fNext = deque->front->next;
        fNext->prev = NULL;
        deque->front->next = NULL;
        delDoublyListNode(deque->front);
        deque->front = fNext; // Atualizar o nó cabeça
    }
    // Desenfileirar do fim
    else {
        val = peekLast(deque); // Guardar o valor do nó cauda
        DoublyListNode *rPrev = deque->rear->prev;
        rPrev->next = NULL;
        deque->rear->prev = NULL;
        delDoublyListNode(deque->rear);
        deque->rear = rPrev; // Atualizar o nó cauda
    }
    deque->queSize--; // Atualizar o tamanho da fila dupla
    return val;
}

/* Desenfileirar do início */
int popFirst(LinkedListDeque *deque) {
    return pop(deque, true);
}

/* Desenfileirar do fim */
int popLast(LinkedListDeque *deque) {
    return pop(deque, false);
}

/* Imprimir a fila dupla */
void printLinkedListDeque(LinkedListDeque *deque) {
    int *arr = malloc(sizeof(int) * deque->queSize);
    // Copiar os valores da lista encadeada para um vetor
    int i;
    DoublyListNode *node;
    for (i = 0, node = deque->front; i < deque->queSize; i++) {
        arr[i] = node->val;
        node = node->next;
    }
    printArray(arr, deque->queSize);
    free(arr);
}

/* Código de teste */
int main() {
    /* Inicializar a fila dupla */
    LinkedListDeque *deque = newLinkedListDeque();
    pushLast(deque, 3);
    pushLast(deque, 2);
    pushLast(deque, 5);
    printf("deque = ");
    printLinkedListDeque(deque);

    /* Consultar os elementos do início e do fim */
    int peekFirstNum = peekFirst(deque);
    printf("Elemento do início (peekFirst) = %d\r\n", peekFirstNum);
    int peekLastNum = peekLast(deque);
    printf("Elemento do fim (peekLast) = %d\r\n", peekLastNum);

    /* Enfileirar elementos */
    pushLast(deque, 4);
    printf("Após enfileirar 4 no fim, deque = ");
    printLinkedListDeque(deque);
    pushFirst(deque, 1);
    printf("Após enfileirar 1 no início, deque = ");
    printLinkedListDeque(deque);

    /* Desenfileirar elementos das duas extremidades */
    int popLastNum = popLast(deque);
    printf("Desenfileirado do fim (popLast) = %d, após a remoção, deque = ", popLastNum);
    printLinkedListDeque(deque);
    int popFirstNum = popFirst(deque);
    printf("Desenfileirado do início (popFirst) = %d, após a remoção, deque = ", popFirstNum);
    printLinkedListDeque(deque);

    /* Obter o tamanho da fila dupla */
    int dequeSize = size(deque);
    printf("Tamanho da fila dupla = %d\r\n", dequeSize);

    /* Verificar se a fila dupla está vazia */
    bool isEmpty = empty(deque);
    printf("A fila dupla está vazia = %s\r\n", isEmpty ? "true" : "false");

    // Liberar a memória alocada
    delLinkedListdeque(deque);

    return 0;
}
