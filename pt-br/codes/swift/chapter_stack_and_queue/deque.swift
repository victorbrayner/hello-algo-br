/**
 * File: deque.swift
 * Created Time: 2023-01-14
 * Author: nuomi1 (nuomi1@qq.com)
 */

@main
enum Deque {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila dupla */
        // Swift não tem classe de fila dupla nativa; usar Array como fila dupla
        var deque: [Int] = []

        /* Enfileirar elementos */
        deque.append(2)
        deque.append(5)
        deque.append(4)
        deque.insert(3, at: 0)
        deque.insert(1, at: 0)
        print("deque = \(deque)")

        /* Consultar os elementos do início e do fim */
        let peekFirst = deque.first!
        print("Elemento do início (peekFirst) = \(peekFirst)")
        let peekLast = deque.last!
        print("Elemento do fim (peekLast) = \(peekLast)")

        /* Desenfileirar elementos das duas extremidades */
        // Com Array, removeFirst tem complexidade de tempo O(n)
        let popFirst = deque.removeFirst()
        print("Desenfileirado do início (popFirst) = \(popFirst), após a remoção, deque = \(deque)")
        let popLast = deque.removeLast()
        print("Desenfileirado do fim (popLast) = \(popLast), após a remoção, deque = \(deque)")

        /* Obter o tamanho da fila dupla */
        let size = deque.count
        print("Tamanho da fila dupla = \(size)")

        /* Verificar se a fila dupla está vazia */
        let isEmpty = deque.isEmpty
        print("A fila dupla está vazia = \(isEmpty)")
    }
}
