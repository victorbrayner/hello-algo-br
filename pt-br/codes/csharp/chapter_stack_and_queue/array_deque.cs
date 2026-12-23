/**
 * File: array_deque.cs
 * Created Time: 2023-03-08
 * Author: hpstory (hpstory1024@163.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Fila dupla implementada com vetor circular */
public class ArrayDeque {
    int[] nums;  // Vetor que armazena os elementos da fila dupla
    int front;   // Índice do elemento do início da fila
    int queSize; // Tamanho da fila dupla

    /* Construtor */
    public ArrayDeque(int capacity) {
        nums = new int[capacity];
        front = queSize = 0;
    }

    /* Obter a capacidade da fila dupla */
    int Capacity() {
        return nums.Length;
    }

    /* Obter o tamanho da fila dupla */
    public int Size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    public bool IsEmpty() {
        return queSize == 0;
    }

    /* Calcular o índice no vetor circular */
    int Index(int i) {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        return (i + Capacity()) % Capacity();
    }

    /* Enfileirar no início */
    public void PushFirst(int num) {
        if (queSize == Capacity()) {
            Console.WriteLine("A fila dupla está cheia");
            return;
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        front = Index(front - 1);
        // Adicionar num ao início da fila
        nums[front] = num;
        queSize++;
    }

    /* Enfileirar no fim */
    public void PushLast(int num) {
        if (queSize == Capacity()) {
            Console.WriteLine("A fila dupla está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        int rear = Index(front + queSize);
        // Adicionar num ao fim da fila
        nums[rear] = num;
        queSize++;
    }

    /* Desenfileirar do início */
    public int PopFirst() {
        int num = PeekFirst();
        // Avançar o índice do início da fila em uma posição
        front = Index(front + 1);
        queSize--;
        return num;
    }

    /* Desenfileirar do fim */
    public int PopLast() {
        int num = PeekLast();
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int PeekFirst() {
        if (IsEmpty()) {
            throw new InvalidOperationException();
        }
        return nums[front];
    }

    /* Consultar o elemento do fim */
    public int PeekLast() {
        if (IsEmpty()) {
            throw new InvalidOperationException();
        }
        // Calcular o índice do último elemento da fila
        int last = Index(front + queSize - 1);
        return nums[last];
    }

    /* Retornar um vetor para impressão */
    public int[] ToArray() {
        // Copiar apenas os elementos que estão na fila dupla
        int[] res = new int[queSize];
        for (int i = 0, j = front; i < queSize; i++, j++) {
            res[i] = nums[Index(j)];
        }
        return res;
    }
}

public class array_deque {
    [Test]
    public void Test() {
        /* Inicializar a fila dupla */
        ArrayDeque deque = new(10);
        deque.PushLast(3);
        deque.PushLast(2);
        deque.PushLast(5);
        Console.WriteLine("deque = " + string.Join(" ", deque.ToArray()));

        /* Consultar os elementos do início e do fim */
        int peekFirst = deque.PeekFirst();
        Console.WriteLine("Elemento do início (peekFirst) = " + peekFirst);
        int peekLast = deque.PeekLast();
        Console.WriteLine("Elemento do fim (peekLast) = " + peekLast);

        /* Enfileirar elementos */
        deque.PushLast(4);
        Console.WriteLine("Após enfileirar 4 no fim, deque = " + string.Join(" ", deque.ToArray()));
        deque.PushFirst(1);
        Console.WriteLine("Após enfileirar 1 no início, deque = " + string.Join(" ", deque.ToArray()));

        /* Desenfileirar elementos das duas extremidades */
        int popLast = deque.PopLast();
        Console.WriteLine("Desenfileirado do fim = " + popLast + ", após a remoção, deque = " + string.Join(" ", deque.ToArray()));
        int popFirst = deque.PopFirst();
        Console.WriteLine("Desenfileirado do início = " + popFirst + ", após a remoção, deque = " + string.Join(" ", deque.ToArray()));

        /* Obter o tamanho da fila dupla */
        int size = deque.Size();
        Console.WriteLine("Tamanho da fila dupla = " + size);

        /* Verificar se a fila dupla está vazia */
        bool isEmpty = deque.IsEmpty();
        Console.WriteLine("A fila dupla está vazia = " + isEmpty);
    }
}
