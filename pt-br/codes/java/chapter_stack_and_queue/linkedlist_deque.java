/**
 * File: linkedlist_deque.java
 * Created Time: 2023-01-20
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

/* Nó da lista duplamente encadeada */
class ListNode {
    int val; // Valor do nó
    ListNode next; // Referência ao próximo nó
    ListNode prev; // Referência ao nó anterior

    ListNode(int val) {
        this.val = val;
        prev = next = null;
    }
}

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
    private ListNode front, rear; // front aponta para o nó cabeça e rear, para o nó cauda
    private int queSize = 0; // Tamanho da fila dupla

    public LinkedListDeque() {
        front = rear = null;
    }

    /* Obter o tamanho da fila dupla */
    public int size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    public boolean isEmpty() {
        return size() == 0;
    }

    /* Enfileirar em qualquer das extremidades */
    private void push(int num, boolean isFront) {
        ListNode node = new ListNode(num);
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (isEmpty())
            front = rear = node;
        // Enfileirar no início
        else if (isFront) {
            // Adicionar node ao início da lista encadeada
            front.prev = node;
            node.next = front;
            front = node; // Atualizar o nó cabeça
        // Enfileirar no fim
        } else {
            // Adicionar node ao final da lista encadeada
            rear.next = node;
            node.prev = rear;
            rear = node; // Atualizar o nó cauda
        }
        queSize++; // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    public void pushFirst(int num) {
        push(num, true);
    }

    /* Enfileirar no fim */
    public void pushLast(int num) {
        push(num, false);
    }

    /* Desenfileirar de qualquer das extremidades */
    private int pop(boolean isFront) {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        int val;
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (queSize == 1) {
            val = front.val;
            front = null;
            rear = null;
        }
        // Desenfileirar do início
        else if (isFront) {
            val = front.val; // Guardar o valor do nó cabeça
            // Remover o nó cabeça
            ListNode fNext = front.next;
            fNext.prev = null;
            front.next = null;
            front = fNext; // Atualizar o nó cabeça
        // Desenfileirar do fim
        } else {
            val = rear.val; // Guardar o valor do nó cauda
            // Remover o nó cauda
            ListNode rPrev = rear.prev;
            rPrev.next = null;
            rear.prev = null;
            rear = rPrev; // Atualizar o nó cauda
        }
        queSize--; // Atualizar o tamanho da fila dupla
        return val;
    }

    /* Desenfileirar do início */
    public int popFirst() {
        return pop(true);
    }

    /* Desenfileirar do fim */
    public int popLast() {
        return pop(false);
    }

    /* Consultar o elemento do início */
    public int peekFirst() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return front.val;
    }

    /* Consultar o elemento do fim */
    public int peekLast() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return rear.val;
    }

    /* Retornar um vetor para impressão */
    public int[] toArray() {
        ListNode node = front;
        int[] res = new int[size()];
        for (int i = 0; i < res.length; i++) {
            res[i] = node.val;
            node = node.next;
        }
        return res;
    }
}

public class linkedlist_deque {
    public static void main(String[] args) {
        /* Inicializar a fila dupla */
        LinkedListDeque deque = new LinkedListDeque();
        deque.pushLast(3);
        deque.pushLast(2);
        deque.pushLast(5);
        System.out.println("deque = " + Arrays.toString(deque.toArray()));

        /* Consultar os elementos do início e do fim */
        int peekFirst = deque.peekFirst();
        System.out.println("Elemento do início (peekFirst) = " + peekFirst);
        int peekLast = deque.peekLast();
        System.out.println("Elemento do fim (peekLast) = " + peekLast);

        /* Enfileirar elementos */
        deque.pushLast(4);
        System.out.println("Após enfileirar 4 no fim, deque = " + Arrays.toString(deque.toArray()));
        deque.pushFirst(1);
        System.out.println("Após enfileirar 1 no início, deque = " + Arrays.toString(deque.toArray()));

        /* Desenfileirar elementos das duas extremidades */
        int popLast = deque.popLast();
        System.out.println("Desenfileirado do fim = " + popLast + ", após a remoção, deque = " + Arrays.toString(deque.toArray()));
        int popFirst = deque.popFirst();
        System.out.println("Desenfileirado do início = " + popFirst + ", após a remoção, deque = " + Arrays.toString(deque.toArray()));

        /* Obter o tamanho da fila dupla */
        int size = deque.size();
        System.out.println("Tamanho da fila dupla = " + size);

        /* Verificar se a fila dupla está vazia */
        boolean isEmpty = deque.isEmpty();
        System.out.println("A fila dupla está vazia = " + isEmpty);
    }
}
