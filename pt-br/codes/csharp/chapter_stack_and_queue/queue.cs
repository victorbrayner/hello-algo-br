/**
 * File: queue.cs
 * Created Time: 2022-12-23
 * Author: haptear (haptear@hotmail.com)
 */

namespace hello_algo.chapter_stack_and_queue;

public class queue {
    [Test]
    public void Test() {
        /* Inicializar a fila */
        Queue<int> queue = new();

        /* Enfileirar elementos */
        queue.Enqueue(1);
        queue.Enqueue(3);
        queue.Enqueue(2);
        queue.Enqueue(5);
        queue.Enqueue(4);
        Console.WriteLine("queue = " + string.Join(",", queue));

        /* Consultar o elemento do início */
        int peek = queue.Peek();
        Console.WriteLine("Elemento do início (peek) = " + peek);

        /* Desenfileirar um elemento */
        int pop = queue.Dequeue();
        Console.WriteLine("Elemento desenfileirado (pop) = " + pop + ", após desenfileirar, queue = " + string.Join(",", queue));

        /* Obter o tamanho da fila */
        int size = queue.Count;
        Console.WriteLine("Tamanho da fila = " + size);

        /* Verificar se a fila está vazia */
        bool isEmpty = queue.Count == 0;
        Console.WriteLine("A fila está vazia = " + isEmpty);
    }
}
