/**
 * File: array_stack.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

/* Pilha implementada com vetor */
class ArrayStack {
    private ArrayList<Integer> stack;

    public ArrayStack() {
        // Inicializar a lista (vetor dinâmico)
        stack = new ArrayList<>();
    }

    /* Obter o tamanho da pilha */
    public int size() {
        return stack.size();
    }

    /* Verificar se a pilha está vazia */
    public boolean isEmpty() {
        return size() == 0;
    }

    /* Empilhar um elemento */
    public void push(int num) {
        stack.add(num);
    }

    /* Desempilhar o elemento do topo */
    public int pop() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return stack.remove(size() - 1);
    }

    /* Consultar o elemento do topo */
    public int peek() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return stack.get(size() - 1);
    }

    /* Retornar os elementos da lista em um vetor */
    public Object[] toArray() {
        return stack.toArray();
    }
}

public class array_stack {
    public static void main(String[] args) {
        /* Inicializar a pilha */
        ArrayStack stack = new ArrayStack();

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
