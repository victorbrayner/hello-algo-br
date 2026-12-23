/**
 * File: array_queue.swift
 * Created Time: 2023-01-11
 * Author: nuomi1 (nuomi1@qq.com)
 */

/* Fila implementada com vetor circular */
class ArrayQueue {
    private var nums: [Int] // Vetor que armazena os elementos da fila
    private var front: Int // Índice do elemento do início da fila
    private var _size: Int // Tamanho da fila

    init(capacity: Int) {
        // Inicializar o vetor
        nums = Array(repeating: 0, count: capacity)
        front = 0
        _size = 0
    }

    /* Obter a capacidade da fila */
    func capacity() -> Int {
        nums.count
    }

    /* Obter o tamanho da fila */
    func size() -> Int {
        _size
    }

    /* Verificar se a fila está vazia */
    func isEmpty() -> Bool {
        size() == 0
    }

    /* Enfileirar um elemento */
    func push(num: Int) {
        if size() == capacity() {
            print("A fila está cheia")
            return
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        let rear = (front + size()) % capacity()
        // Adicionar num ao fim da fila
        nums[rear] = num
        _size += 1
    }

    /* Desenfileirar do início */
    @discardableResult
    func pop() -> Int {
        let num = peek()
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        front = (front + 1) % capacity()
        _size -= 1
        return num
    }

    /* Consultar o elemento do início */
    func peek() -> Int {
        if isEmpty() {
            fatalError("A fila está vazia")
        }
        return nums[front]
    }

    /* Retornar os elementos da fila em um vetor */
    func toArray() -> [Int] {
        // Copiar apenas os elementos que estão na fila
        (front ..< front + size()).map { nums[$0 % capacity()] }
    }
}

@main
enum _ArrayQueue {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila */
        let capacity = 10
        let queue = ArrayQueue(capacity: capacity)

        /* Enfileirar elementos */
        queue.push(num: 1)
        queue.push(num: 3)
        queue.push(num: 2)
        queue.push(num: 5)
        queue.push(num: 4)
        print("queue = \(queue.toArray())")

        /* Consultar o elemento do início */
        let peek = queue.peek()
        print("Elemento do início (peek) = \(peek)")

        /* Desenfileirar um elemento */
        let pop = queue.pop()
        print("Elemento desenfileirado (pop) = \(pop), após desenfileirar, queue = \(queue.toArray())")

        /* Obter o tamanho da fila */
        let size = queue.size()
        print("Tamanho da fila = \(size)")

        /* Verificar se a fila está vazia */
        let isEmpty = queue.isEmpty()
        print("A fila está vazia = \(isEmpty)")

        /* Testar o vetor circular */
        for i in 0 ..< 10 {
            queue.push(num: i)
            queue.pop()
            print("Após a rodada de enfileirar e desenfileirar nº \(i), queue = \(queue.toArray())")
        }
    }
}
