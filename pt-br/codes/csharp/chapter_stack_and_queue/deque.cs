/**
 * File: deque.cs
 * Created Time: 2022-12-30
 * Author: moonache (microin1301@outlook.com)
 */

namespace hello_algo.chapter_stack_and_queue;

public class deque {
    [Test]
    public void Test() {
        /* Inicializar a fila dupla */
        // Em C#, usar LinkedList como fila dupla
        LinkedList<int> deque = new();

        /* Enfileirar elementos */
        deque.AddLast(2);   // Enfileirar no fim
        deque.AddLast(5);
        deque.AddLast(4);
        deque.AddFirst(3);  // Enfileirar no início
        deque.AddFirst(1);
        Console.WriteLine("deque = " + string.Join(",", deque));

        /* Consultar os elementos do início e do fim */
        int? peekFirst = deque.First?.Value;  // Elemento do início
        Console.WriteLine("Elemento do início (peekFirst) = " + peekFirst);
        int? peekLast = deque.Last?.Value;    // Elemento do fim
        Console.WriteLine("Elemento do fim (peekLast) = " + peekLast);

        /* Desenfileirar elementos das duas extremidades */
        deque.RemoveFirst();  // Remover o elemento do início
        Console.WriteLine("Após remover o elemento do início, deque = " + string.Join(",", deque));
        deque.RemoveLast();   // Remover o elemento do fim
        Console.WriteLine("Após remover o elemento do fim, deque = " + string.Join(",", deque));

        /* Obter o tamanho da fila dupla */
        int size = deque.Count;
        Console.WriteLine("Tamanho da fila dupla = " + size);

        /* Verificar se a fila dupla está vazia */
        bool isEmpty = deque.Count == 0;
        Console.WriteLine("A fila dupla está vazia = " + isEmpty);
    }
}
