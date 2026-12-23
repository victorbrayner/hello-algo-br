/**
 * File: array_queue.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Fila implementada com vetor circular */
class ArrayQueue {
    int[] nums;  // Vetor que armazena os elementos da fila
    int front;   // Índice do elemento do início da fila
    int queSize; // Tamanho da fila

    public ArrayQueue(int capacity) {
        nums = new int[capacity];
        front = queSize = 0;
    }

    /* Obter a capacidade da fila */
    int Capacity() {
        return nums.Length;
    }

    /* Obter o tamanho da fila */
    public int Size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    public bool IsEmpty() {
        return queSize == 0;
    }

    /* Enfileirar um elemento */
    public void Push(int num) {
        if (queSize == Capacity()) {
            Console.WriteLine("A fila está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        int rear = (front + queSize) % Capacity();
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    public int Pop() {
        int num = Peek();
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        front = (front + 1) % Capacity();
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int Peek() {
        if (IsEmpty())
            throw new Exception();
        return nums[front];
    }

    /* Retornar os elementos da fila em um vetor */
    public int[] ToArray() {
        // Copiar apenas os elementos que estão na fila
        int[] res = new int[queSize];
        for (int i = 0, j = front; i < queSize; i++, j++) {
            res[i] = nums[j % this.Capacity()];
        }
        return res;
    }
}

public class array_queue {
    [Test]
    public void Test() {
        /* Inicializar a fila */
        int capacity = 10;
        ArrayQueue queue = new(capacity);

        /* Enfileirar elementos */
        queue.Push(1);
        queue.Push(3);
        queue.Push(2);
        queue.Push(5);
        queue.Push(4);
        Console.WriteLine("queue = " + string.Join(",", queue.ToArray()));

        /* Consultar o elemento do início */
        int peek = queue.Peek();
        Console.WriteLine("Elemento do início (peek) = " + peek);

        /* Desenfileirar um elemento */
        int pop = queue.Pop();
        Console.WriteLine("Elemento desenfileirado (pop) = " + pop + ", após desenfileirar, queue = " + string.Join(",", queue.ToArray()));

        /* Obter o tamanho da fila */
        int size = queue.Size();
        Console.WriteLine("Tamanho da fila = " + size);

        /* Verificar se a fila está vazia */
        bool isEmpty = queue.IsEmpty();
        Console.WriteLine("A fila está vazia = " + isEmpty);

        /* Testar o vetor circular */
        for (int i = 0; i < 10; i++) {
            queue.Push(i);
            queue.Pop();
            Console.WriteLine("Após a rodada " + i + " de enfileirar e desenfileirar, queue = " + string.Join(",", queue.ToArray()));
        }
    }
}
