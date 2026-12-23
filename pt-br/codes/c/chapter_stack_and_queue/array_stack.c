/**
 * File: array_stack.c
 * Created Time: 2023-01-12
 * Author: Zero (glj0@outlook.com)
 */

#include "../utils/common.h"

#define MAX_SIZE 5000

/* Pilha implementada com vetor */
typedef struct {
    int *data;
    int size;
} ArrayStack;

/* Construtor */
ArrayStack *newArrayStack() {
    ArrayStack *stack = malloc(sizeof(ArrayStack));
    // Alocar logo de início um vetor grande, para evitar expansões
    stack->data = malloc(sizeof(int) * MAX_SIZE);
    stack->size = 0;
    return stack;
}

/* Destrutor */
void delArrayStack(ArrayStack *stack) {
    free(stack->data);
    free(stack);
}

/* Obter o tamanho da pilha */
int size(ArrayStack *stack) {
    return stack->size;
}

/* Verificar se a pilha está vazia */
bool isEmpty(ArrayStack *stack) {
    return stack->size == 0;
}

/* Empilhar um elemento */
void push(ArrayStack *stack, int num) {
    if (stack->size == MAX_SIZE) {
        printf("A pilha está cheia\n");
        return;
    }
    stack->data[stack->size] = num;
    stack->size++;
}

/* Consultar o elemento do topo */
int peek(ArrayStack *stack) {
    if (stack->size == 0) {
        printf("A pilha está vazia\n");
        return INT_MAX;
    }
    return stack->data[stack->size - 1];
}

/* Desempilhar o elemento do topo */
int pop(ArrayStack *stack) {
    int val = peek(stack);
    stack->size--;
    return val;
}

/* Código de teste */
int main() {
    /* Inicializar a pilha */
    ArrayStack *stack = newArrayStack();

    /* Empilhar elementos */
    push(stack, 1);
    push(stack, 3);
    push(stack, 2);
    push(stack, 5);
    push(stack, 4);
    printf("stack = ");
    printArray(stack->data, stack->size);

    /* Consultar o elemento do topo */
    int val = peek(stack);
    printf("Elemento do topo (top) = %d\n", val);

    /* Desempilhar um elemento */
    val = pop(stack);
    printf("Elemento desempilhado (pop) = %d, após desempilhar, stack = ", val);
    printArray(stack->data, stack->size);

    /* Obter o tamanho da pilha */
    int size = stack->size;
    printf("Tamanho da pilha = %d\n", size);

    /* Verificar se a pilha está vazia */
    bool empty = isEmpty(stack);
    printf("A pilha está vazia = %s\n", empty ? "true" : "false");

    // Liberar a memória alocada
    delArrayStack(stack);

    return 0;
}
