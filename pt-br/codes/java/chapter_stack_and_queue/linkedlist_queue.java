/**
 * File: linkedlist_queue.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

/* Fila implementada com lista encadeada */
class LinkedListQueue {
    private ListNode front, rear; // front aponta para o nó cabeça e rear, para o nó cauda
    private int queSize = 0;

    public LinkedListQueue() {
        front = null;
        rear = null;
    }

    /* Obter o tamanho da fila */
    public int size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    public boolean isEmpty() {
        return size() == 0;
    }

    /* Enfileirar um elemento */
    public void push(int num) {
        // Adicionar um nó com num depois do nó cauda
        ListNode node = new ListNode(num);
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if (front == null) {
            front = node;
            rear = node;
        // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        } else {
            rear.next = node;
            rear = node;
        }
        queSize++;
    }

    /* Desenfileirar do início */
    public int pop() {
        int num = peek();
        // Remover o nó cabeça
        front = front.next;
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int peek() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return front.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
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

public class linkedlist_queue {
    public static void main(String[] args) {
        /* Inicializar a fila */
        LinkedListQueue queue = new LinkedListQueue();

        /* Enfileirar elementos */
        queue.push(1);
        queue.push(3);
        queue.push(2);
        queue.push(5);
        queue.push(4);
        System.out.println("queue = " + Arrays.toString(queue.toArray()));

        /* Consultar o elemento do início */
        int peek = queue.peek();
        System.out.println("Elemento do início (peek) = " + peek);

        /* Desenfileirar um elemento */
        int pop = queue.pop();
        System.out.println("Elemento desenfileirado (pop) = " + pop + ", após desenfileirar, queue = " + Arrays.toString(queue.toArray()));

        /* Obter o tamanho da fila */
        int size = queue.size();
        System.out.println("Tamanho da fila = " + size);

        /* Verificar se a fila está vazia */
        boolean isEmpty = queue.isEmpty();
        System.out.println("A fila está vazia = " + isEmpty);
    }
}
