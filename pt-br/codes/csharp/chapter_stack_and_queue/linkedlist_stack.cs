/**
 * File: linkedlist_stack.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Pilha implementada com lista encadeada */
class LinkedListStack {
    ListNode? stackPeek;  // Usar o nó cabeça como topo da pilha
    int stkSize = 0;   // Tamanho da pilha

    public LinkedListStack() {
        stackPeek = null;
    }

    /* Obter o tamanho da pilha */
    public int Size() {
        return stkSize;
    }

    /* Verificar se a pilha está vazia */
    public bool IsEmpty() {
        return Size() == 0;
    }

    /* Empilhar um elemento */
    public void Push(int num) {
        ListNode node = new(num) {
            next = stackPeek
        };
        stackPeek = node;
        stkSize++;
    }

    /* Desempilhar o elemento do topo */
    public int Pop() {
        int num = Peek();
        stackPeek = stackPeek!.next;
        stkSize--;
        return num;
    }

    /* Consultar o elemento do topo */
    public int Peek() {
        if (IsEmpty())
            throw new Exception();
        return stackPeek!.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    public int[] ToArray() {
        if (stackPeek == null)
            return [];

        ListNode? node = stackPeek;
        int[] res = new int[Size()];
        for (int i = res.Length - 1; i >= 0; i--) {
            res[i] = node!.val;
            node = node.next;
        }
        return res;
    }
}

public class linkedlist_stack {
    [Test]
    public void Test() {
        /* Inicializar a pilha */
        LinkedListStack stack = new();

        /* Empilhar elementos */
        stack.Push(1);
        stack.Push(3);
        stack.Push(2);
        stack.Push(5);
        stack.Push(4);
        Console.WriteLine("stack = " + string.Join(",", stack.ToArray()));

        /* Consultar o elemento do topo */
        int peek = stack.Peek();
        Console.WriteLine("Elemento do topo (peek) = " + peek);

        /* Desempilhar um elemento */
        int pop = stack.Pop();
        Console.WriteLine("Elemento desempilhado (pop) = " + pop + ", após desempilhar, stack = " + string.Join(",", stack.ToArray()));

        /* Obter o tamanho da pilha */
        int size = stack.Size();
        Console.WriteLine("Tamanho da pilha = " + size);

        /* Verificar se a pilha está vazia */
        bool isEmpty = stack.IsEmpty();
        Console.WriteLine("A pilha está vazia = " + isEmpty);
    }
}
