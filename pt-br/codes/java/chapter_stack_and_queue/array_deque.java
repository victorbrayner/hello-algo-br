/**
 * File: array_deque.java
 * Created Time: 2023-02-16
 * Author: krahets (krahets@163.com), FangYuan33 (374072213@qq.com)
 */

package chapter_stack_and_queue;

import java.util.*;

/* Fila dupla implementada com vetor circular */
class ArrayDeque {
    private int[] nums; // Vetor que armazena os elementos da fila dupla
    private int front; // Índice do elemento do início da fila
    private int queSize; // Tamanho da fila dupla

    /* Construtor */
    public ArrayDeque(int capacity) {
        this.nums = new int[capacity];
        front = queSize = 0;
    }

    /* Obter a capacidade da fila dupla */
    public int capacity() {
        return nums.length;
    }

    /* Obter o tamanho da fila dupla */
    public int size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    public boolean isEmpty() {
        return queSize == 0;
    }

    /* Calcular o índice no vetor circular */
    private int index(int i) {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        return (i + capacity()) % capacity();
    }

    /* Enfileirar no início */
    public void pushFirst(int num) {
        if (queSize == capacity()) {
            System.out.println("A fila dupla está cheia");
            return;
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        front = index(front - 1);
        // Adicionar num ao início da fila
        nums[front] = num;
        queSize++;
    }

    /* Enfileirar no fim */
    public void pushLast(int num) {
        if (queSize == capacity()) {
            System.out.println("A fila dupla está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        int rear = index(front + queSize);
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    public int popFirst() {
        int num = peekFirst();
        // Avançar o índice do início da fila em uma posição
        front = index(front + 1);
        queSize--;
        return num;
    }

    /* Desenfileirar do fim */
    public int popLast() {
        int num = peekLast();
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int peekFirst() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        return nums[front];
    }

    /* Consultar o elemento do fim */
    public int peekLast() {
        if (isEmpty())
            throw new IndexOutOfBoundsException();
        // Calcular o índice do último elemento da fila
        int last = index(front + queSize - 1);
        return nums[last];
    }

    /* Retornar um vetor para impressão */
    public int[] toArray() {
        // Copiar apenas os elementos que estão na fila dupla
        int[] res = new int[queSize];
        for (int i = 0, j = front; i < queSize; i++, j++) {
            res[i] = nums[index(j)];
        }
        return res;
    }
}

public class array_deque {
    public static void main(String[] args) {
        /* Inicializar a fila dupla */
        ArrayDeque deque = new ArrayDeque(10);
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
