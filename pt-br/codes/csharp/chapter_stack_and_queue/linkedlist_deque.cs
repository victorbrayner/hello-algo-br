/**
 * File: linkedlist_deque.cs
 * Created Time: 2023-03-08
 * Author: hpstory (hpstory1024@163.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Nó da lista duplamente encadeada */
public class ListNode(int val) {
    public int val = val;       // Valor do nó
    public ListNode? next = null; // Referência ao próximo nó
    public ListNode? prev = null; // Referência ao nó anterior
}

/* Fila dupla implementada com lista duplamente encadeada */
public class LinkedListDeque {
    ListNode? front, rear; // front aponta para o nó cabeça e rear, para o nó cauda
    int queSize = 0;      // Tamanho da fila dupla

    public LinkedListDeque() {
        front = null;
        rear = null;
    }

    /* Obter o tamanho da fila dupla */
    public int Size() {
        return queSize;
    }

    /* Verificar se a fila dupla está vazia */
    public bool IsEmpty() {
        return Size() == 0;
    }

    /* Enfileirar em qualquer das extremidades */
    void Push(int num, bool isFront) {
        ListNode node = new(num);
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (IsEmpty()) {
            front = node;
            rear = node;
        }
        // Enfileirar no início
        else if (isFront) {
            // Adicionar node ao início da lista encadeada
            front!.prev = node;
            node.next = front;
            front = node; // Atualizar o nó cabeça                           
        }
        // Enfileirar no fim
        else {
            // Adicionar node ao final da lista encadeada
            rear!.next = node;
            node.prev = rear;
            rear = node;  // Atualizar o nó cauda
        }

        queSize++; // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    public void PushFirst(int num) {
        Push(num, true);
    }

    /* Enfileirar no fim */
    public void PushLast(int num) {
        Push(num, false);
    }

    /* Desenfileirar de qualquer das extremidades */
    int? Pop(bool isFront) {
        if (IsEmpty())
            throw new Exception();
        int? val;
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (queSize == 1) {
            val = front!.val;
            front = null;
            rear = null;
        }
        // Desenfileirar do início
        else if (isFront) {
            val = front!.val; // Guardar o valor do nó cabeça
            // Remover o nó cabeça
            ListNode? fNext = front?.next;
            fNext!.prev = null;
            front.next = null;
            front = fNext;   // Atualizar o nó cabeça
        }
        // Desenfileirar do fim
        else {
            val = rear!.val;  // Guardar o valor do nó cauda
            // Remover o nó cauda
            ListNode? rPrev = rear?.prev;
            rPrev!.next = null;
            rear.prev = null;
            rear = rPrev;    // Atualizar o nó cauda
        }

        queSize--; // Atualizar o tamanho da fila dupla
        return val;
    }

    /* Desenfileirar do início */
    public int? PopFirst() {
        return Pop(true);
    }

    /* Desenfileirar do fim */
    public int? PopLast() {
        return Pop(false);
    }

    /* Consultar o elemento do início */
    public int? PeekFirst() {
        if (IsEmpty())
            throw new Exception();
        return front?.val;
    }

    /* Consultar o elemento do fim */
    public int? PeekLast() {
        if (IsEmpty())
            throw new Exception();
        return rear?.val;
    }

    /* Retornar um vetor para impressão */
    public int?[] ToArray() {
        ListNode? node = front;
        int?[] res = new int?[Size()];
        for (int i = 0; i < res.Length; i++) {
            res[i] = node?.val;
            node = node?.next;
        }

        return res;
    }
}

public class linkedlist_deque {
    [Test]
    public void Test() {
        /* Inicializar a fila dupla */
        LinkedListDeque deque = new();
        deque.PushLast(3);
        deque.PushLast(2);
        deque.PushLast(5);
        Console.WriteLine("deque = " + string.Join(" ", deque.ToArray()));

        /* Consultar os elementos do início e do fim */
        int? peekFirst = deque.PeekFirst();
        Console.WriteLine("Elemento do início (peekFirst) = " + peekFirst);
        int? peekLast = deque.PeekLast();
        Console.WriteLine("Elemento do fim (peekLast) = " + peekLast);

        /* Enfileirar elementos */
        deque.PushLast(4);
        Console.WriteLine("Após enfileirar 4 no fim, deque = " + string.Join(" ", deque.ToArray()));
        deque.PushFirst(1);
        Console.WriteLine("Após enfileirar 1 no início, deque = " + string.Join(" ", deque.ToArray()));

        /* Desenfileirar elementos das duas extremidades */
        int? popLast = deque.PopLast();
        Console.WriteLine("Desenfileirado do fim = " + popLast + ", após a remoção, deque = " + string.Join(" ", deque.ToArray()));
        int? popFirst = deque.PopFirst();
        Console.WriteLine("Desenfileirado do início = " + popFirst + ", após a remoção, deque = " + string.Join(" ", deque.ToArray()));

        /* Obter o tamanho da fila dupla */
        int size = deque.Size();
        Console.WriteLine("Tamanho da fila dupla = " + size);

        /* Verificar se a fila dupla está vazia */
        bool isEmpty = deque.IsEmpty();
        Console.WriteLine("A fila dupla está vazia = " + isEmpty);
    }
}
