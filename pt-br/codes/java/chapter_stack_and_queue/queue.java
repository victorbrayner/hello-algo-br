/**
 * File: queue.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

public class queue {
    public static void main(String[] args) {
        /* Inicializar a fila */
        Queue<Integer> queue = new LinkedList<>();

        /* Enfileirar elementos */
        queue.offer(1);
        queue.offer(3);
        queue.offer(2);
        queue.offer(5);
        queue.offer(4);
        System.out.println("queue = " + queue);

        /* Consultar o elemento do início */
        int peek = queue.peek();
        System.out.println("Elemento do início (peek) = " + peek);

        /* Desenfileirar um elemento */
        int pop = queue.poll();
        System.out.println("Elemento desenfileirado (pop) = " + pop + ", após desenfileirar, queue = " + queue);

        /* Obter o tamanho da fila */
        int size = queue.size();
        System.out.println("Tamanho da fila = " + size);

        /* Verificar se a fila está vazia */
        boolean isEmpty = queue.isEmpty();
        System.out.println("A fila está vazia = " + isEmpty);
    }
}
