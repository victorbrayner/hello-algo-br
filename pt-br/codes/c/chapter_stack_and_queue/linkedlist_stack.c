/**
 * File: linkedlist_stack.c
 * Created Time: 2023-01-12
 * Author: Zero (glj0@outlook.com)
 */

#include "../utils/common.h"

/* Pilha implementada com lista encadeada */
typedef struct {
    ListNode *top; // Usar o nó cabeça como topo da pilha
    int size;      // Tamanho da pilha
} LinkedListStack;

/* Construtor */
LinkedListStack *newLinkedListStack() {
    LinkedListStack *s = malloc(sizeof(LinkedListStack));
    s->top = NULL;
    s->size = 0;
    return s;
}

/* Destrutor */
void delLinkedListStack(LinkedListStack *s) {
    while (s->top) {
        ListNode *n = s->top->next;
        free(s->top);
        s->top = n;
    }
    free(s);
}

/* Obter o tamanho da pilha */
int size(LinkedListStack *s) {
    return s->size;
}

/* Verificar se a pilha está vazia */
bool isEmpty(LinkedListStack *s) {
    return size(s) == 0;
}

/* Empilhar um elemento */
void push(LinkedListStack *s, int num) {
    ListNode *node = (ListNode *)malloc(sizeof(ListNode));
    node->next = s->top; // Ligar o novo nó ao topo atual
    node->val = num;     // Definir o valor do novo nó
    s->top = node;       // Atualizar o topo da pilha
    s->size++;           // Atualizar o tamanho da pilha
}

/* Consultar o elemento do topo */
int peek(LinkedListStack *s) {
    if (s->size == 0) {
        printf("A pilha está vazia\n");
        return INT_MAX;
    }
    return s->top->val;
}

/* Desempilhar o elemento do topo */
int pop(LinkedListStack *s) {
    int val = peek(s);
    ListNode *tmp = s->top;
    s->top = s->top->next;
    // Liberar a memória alocada
    free(tmp);
    s->size--;
    return val;
}

/* Código de teste */
int main() {
    /* Inicializar a pilha */
    LinkedListStack *stack = newLinkedListStack();

    /* Empilhar elementos */
    push(stack, 1);
    push(stack, 3);
    push(stack, 2);
    push(stack, 5);
    push(stack, 4);

    printf("stack = ");
    printLinkedList(stack->top);

    /* Consultar o elemento do topo */
    int val = peek(stack);
    printf("Elemento do topo (top) = %d\r\n", val);

    /* Desempilhar um elemento */
    val = pop(stack);
    printf("Elemento desempilhado (pop) = %d, após desempilhar, stack =  ", val);
    printLinkedList(stack->top);

    /* Obter o tamanho da pilha */
    printf("Tamanho da pilha = %d\n", size(stack));

    /* Verificar se a pilha está vazia */
    bool empty = isEmpty(stack);
    printf("A pilha está vazia = %s\n", empty ? "true" : "false");

    // Liberar a memória alocada
    delLinkedListStack(stack);

    return 0;
}
