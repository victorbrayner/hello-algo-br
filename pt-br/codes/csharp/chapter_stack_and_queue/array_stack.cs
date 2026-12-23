/**
 * File: array_stack.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

/* Pilha implementada com vetor */
class ArrayStack {
    List<int> stack;
    public ArrayStack() {
        // Inicializar a lista (vetor dinâmico)
        stack = [];
    }

    /* Obter o tamanho da pilha */
    public int Size() {
        return stack.Count;
    }

    /* Verificar se a pilha está vazia */
    public bool IsEmpty() {
        return Size() == 0;
    }

    /* Empilhar um elemento */
    public void Push(int num) {
        stack.Add(num);
    }

    /* Desempilhar o elemento do topo */
    public int Pop() {
        if (IsEmpty())
            throw new Exception();
        var val = Peek();
        stack.RemoveAt(Size() - 1);
        return val;
    }

    /* Consultar o elemento do topo */
    public int Peek() {
        if (IsEmpty())
            throw new Exception();
        return stack[Size() - 1];
    }

    /* Retornar os elementos da lista em um vetor */
    public int[] ToArray() {
        return [.. stack];
    }
}

public class array_stack {
    [Test]
    public void Test() {
        /* Inicializar a pilha */
        ArrayStack stack = new();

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
