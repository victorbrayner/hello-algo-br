/**
 * File: deque.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

public class deque {
    public static void main(String[] args) {
        /* Inicializar a fila dupla */
        Deque<Integer> deque = new LinkedList<>();
        deque.offerLast(3);
        deque.offerLast(2);
        deque.offerLast(5);
        System.out.println("deque = " + deque);

        /* Consultar os elementos do início e do fim */
        int peekFirst = deque.peekFirst();
        System.out.println("Elemento do início (peekFirst) = " + peekFirst);
        int peekLast = deque.peekLast();
        System.out.println("Elemento do fim (peekLast) = " + peekLast);

        /* Enfileirar elementos */
        deque.offerLast(4);
        System.out.println("Após enfileirar 4 no fim, deque = " + deque);
        deque.offerFirst(1);
        System.out.println("Após enfileirar 1 no início, deque = " + deque);

        /* Desenfileirar elementos das duas extremidades */
        int popLast = deque.pollLast();
        System.out.println("Desenfileirado do fim = " + popLast + ", após a remoção, deque = " + deque);
        int popFirst = deque.pollFirst();
        System.out.println("Desenfileirado do início = " + popFirst + ", após a remoção, deque = " + deque);

        /* Obter o tamanho da fila dupla */
        int size = deque.size();
        System.out.println("Tamanho da fila dupla = " + size);

        /* Verificar se a fila dupla está vazia */
        boolean isEmpty = deque.isEmpty();
        System.out.println("A fila dupla está vazia = " + isEmpty);
    }
}
