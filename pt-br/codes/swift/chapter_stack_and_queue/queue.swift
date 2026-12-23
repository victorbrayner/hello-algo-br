/**
 * File: queue.swift
 * Created Time: 2023-01-11
 * Author: nuomi1 (nuomi1@qq.com)
 */

@main
enum Queue {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila */
        // Swift não tem classe de fila nativa; usar Array como fila
        var queue: [Int] = []

        /* Enfileirar elementos */
        queue.append(1)
        queue.append(3)
        queue.append(2)
        queue.append(5)
        queue.append(4)
        print("queue = \(queue)")

        /* Consultar o elemento do início */
        let peek = queue.first!
        print("Elemento do início (peek) = \(peek)")

        /* Desenfileirar um elemento */
        // Com Array, removeFirst tem complexidade de tempo O(n)
        let pop = queue.removeFirst()
        print("Elemento desenfileirado (pop) = \(pop), após desenfileirar, queue = \(queue)")

        /* Obter o tamanho da fila */
        let size = queue.count
        print("Tamanho da fila = \(size)")

        /* Verificar se a fila está vazia */
        let isEmpty = queue.isEmpty
        print("A fila está vazia = \(isEmpty)")
    }
}
