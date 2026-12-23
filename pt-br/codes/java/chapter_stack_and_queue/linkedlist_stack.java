/**
 * File: linkedlist_stack.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;
import utils.*;

/* Pilha implementada com lista encadeada */
class LinkedListStack {
    private ListNode stackPeek; // Usar o nó cabeça como topo da pilha
    private int stkSize = 0; // Tamanho da pilha

    public LinkedListStack() {
        stackPeek = null;
    }

    /* Obter o tamanho da pilha */
    public int size() {
        return stkSize;
    }

    /* Verificar se a pilha está vazia */
    public boolean isEmpty() {
        return size() == 0;
    }

    /* Empilhar um elemento */
    public void push(int num) {
        ListNode node = new ListNode(num);
        node.next = stackPeek;
        stackPeek = node;
        stkSize++;
    }

    /* Desempilhar o elemento do topo */
    public int pop() {
        int num = peek();
        stackPeek = stackPeek.next;
        stkSize--;
        return num;
    }

    /* Consultar o elemento do topo */
    public int peek() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return stackPeek.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    public int[] toArray() {
        ListNode node = stackPeek;
        int[] res = new int[size()];
        for (int i = res.length - 1; i >= 0; i--) {
            res[i] = node.val;
            node = node.next;
        }
        return res;
    }
}

public class linkedlist_stack {
    public static void main(String[] args) {
        /* Inicializar a pilha */
        LinkedListStack stack = new LinkedListStack();

        /* Empilhar elementos */
        stack.push(1);
        stack.push(3);
        stack.push(2);
        stack.push(5);
        stack.push(4);
        System.out.println("stack = " + Arrays.toString(stack.toArray()));

        /* Consultar o elemento do topo */
        int peek = stack.peek();
        System.out.println("Elemento do topo (peek) = " + peek);

        /* Desempilhar um elemento */
        int pop = stack.pop();
        System.out.println("Elemento desempilhado (pop) = " + pop + ", após desempilhar, stack = " + Arrays.toString(stack.toArray()));

        /* Obter o tamanho da pilha */
        int size = stack.size();
        System.out.println("Tamanho da pilha = " + size);

        /* Verificar se a pilha está vazia */
        boolean isEmpty = stack.isEmpty();
        System.out.println("A pilha está vazia = " + isEmpty);
    }
}
