/**
 * File: stack.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

public class stack {
    [Test]
    public void Test() {
        /* Inicializar a pilha */
        Stack<int> stack = new();

        /* Empilhar elementos */
        stack.Push(1);
        stack.Push(3);
        stack.Push(2);
        stack.Push(5);
        stack.Push(4);
        // stack.ToArray() retorna os elementos em ordem inversa: o topo da pilha fica no índice 0
        Console.WriteLine("stack = " + string.Join(",", stack));

        /* Consultar o elemento do topo */
        int peek = stack.Peek();
        Console.WriteLine("Elemento do topo (peek) = " + peek);

        /* Desempilhar um elemento */
        int pop = stack.Pop();
        Console.WriteLine("Elemento desempilhado (pop) = " + pop + ", após desempilhar, stack = " + string.Join(",", stack));

        /* Obter o tamanho da pilha */
        int size = stack.Count;
        Console.WriteLine("Tamanho da pilha = " + size);

        /* Verificar se a pilha está vazia */
        bool isEmpty = stack.Count == 0;
        Console.WriteLine("A pilha está vazia = " + isEmpty);
    }
}
