/**
 * File: array_queue.java
 * Created Time: 2022-11-25
 * Author: krahets (krahets@163.com)
 */

package chapter_stack_and_queue;

import java.util.*;

/* Fila implementada com vetor circular */
class ArrayQueue {
    private int[] nums; // Vetor que armazena os elementos da fila
    private int front; // Índice do elemento do início da fila
    private int queSize; // Tamanho da fila

    public ArrayQueue(int capacity) {
        nums = new int[capacity];
        front = queSize = 0;
    }

    /* Obter a capacidade da fila */
    public int capacity() {
        return nums.length;
    }

    /* Obter o tamanho da fila */
    public int size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    public boolean isEmpty() {
        return queSize == 0;
    }

    /* Enfileirar um elemento */
    public void push(int num) {
        if (queSize == capacity()) {
            System.out.println("A fila está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        int rear = (front + queSize) % capacity();
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    public int pop() {
        int num = peek();
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        front = (front + 1) % capacity();
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int peek() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return nums[front];
    }

    /* Retornar os elementos da fila em um vetor */
    public int[] toArray() {
        // Copiar apenas os elementos que estão na fila
        int[] res = new int[queSize];
        for (int i = 0, j = front; i < queSize; i++, j++) {
            res[i] = nums[j % capacity()];
        }
        return res;
    }
}

public class array_queue {
    public static void main(String[] args) {
        /* Inicializar a fila */
        int capacity = 10;
        ArrayQueue queue = new ArrayQueue(capacity);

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

        /* Testar o vetor circular */
        for (int i = 0; i < 10; i++) {
            queue.push(i);
            queue.pop();
            System.out.println("Após a rodada " + i + " de enfileirar e desenfileirar, queue = " + Arrays.toString(queue.toArray()));
        }
    }
}
