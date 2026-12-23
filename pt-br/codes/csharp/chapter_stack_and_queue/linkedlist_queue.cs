/**
 * File: linkedlist_queue.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Fila implementada com lista encadeada */
class LinkedListQueue {
    ListNode? front, rear;  // front aponta para o nó cabeça e rear, para o nó cauda 
    int queSize = 0;

    public LinkedListQueue() {
        front = null;
        rear = null;
    }

    /* Obter o tamanho da fila */
    public int Size() {
        return queSize;
    }

    /* Verificar se a fila está vazia */
    public bool IsEmpty() {
        return Size() == 0;
    }

    /* Enfileirar um elemento */
    public void Push(int num) {
        // Adicionar um nó com num depois do nó cauda
        ListNode node = new(num);
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if (front == null) {
            front = node;
            rear = node;
            // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        } else if (rear != null) {
            rear.next = node;
            rear = node;
        }
        queSize++;
    }

    /* Desenfileirar do início */
    public int Pop() {
        int num = Peek();
        // Remover o nó cabeça
        front = front?.next;
        queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    public int Peek() {
        if (IsEmpty())
            throw new Exception();
        return front!.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    public int[] ToArray() {
        if (front == null)
            return [];

        ListNode? node = front;
        int[] res = new int[Size()];
        for (int i = 0; i < res.Length; i++) {
            res[i] = node!.val;
            node = node.next;
        }
        return res;
    }
}

public class linkedlist_queue {
    [Test]
    public void Test() {
        /* Inicializar a fila */
        LinkedListQueue queue = new();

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
    }
}
