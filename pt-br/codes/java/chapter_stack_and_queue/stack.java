/**
 * File: stack.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

public class stack {
    public static void main(String[] args) {
        /* Inicializar a pilha */
        Stack<Integer> stack = new Stack<>();

        /* Empilhar elementos */
        stack.push(1);
        stack.push(3);
        stack.push(2);
        stack.push(5);
        stack.push(4);
        System.out.println("stack = " + stack);

        /* Consultar o elemento do topo */
        int peek = stack.peek();
        System.out.println("Elemento do topo (peek) = " + peek);

        /* Desempilhar um elemento */
        int pop = stack.pop();
        System.out.println("Elemento desempilhado (pop) = " + pop + ", após desempilhar, stack = " + stack);

        /* Obter o tamanho da pilha */
        int size = stack.size();
        System.out.println("Tamanho da pilha = " + size);

        /* Verificar se a pilha está vazia */
        boolean isEmpty = stack.isEmpty();
        System.out.println("A pilha está vazia = " + isEmpty);
    }
}
