/**
 * File: array_deque.swift
 * Created Time: 2023-02-22
 * Author: nuomi1 (nuomi1@qq.com)
 */

/* Fila dupla implementada com vetor circular */
class ArrayDeque {
    private var nums: [Int] // Vetor que armazena os elementos da fila dupla
    private var front: Int // Índice do elemento do início da fila
    private var _size: Int // Tamanho da fila dupla

    /* Construtor */
    init(capacity: Int) {
        nums = Array(repeating: 0, count: capacity)
        front = 0
        _size = 0
    }

    /* Obter a capacidade da fila dupla */
    func capacity() -> Int {
        nums.count
    }

    /* Obter o tamanho da fila dupla */
    func size() -> Int {
        _size
    }

    /* Verificar se a fila dupla está vazia */
    func isEmpty() -> Bool {
        size() == 0
    }

    /* Calcular o índice no vetor circular */
    private func index(i: Int) -> Int {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        (i + capacity()) % capacity()
    }

    /* Enfileirar no início */
    func pushFirst(num: Int) {
        if size() == capacity() {
            print("A fila dupla está cheia")
            return
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        front = index(i: front - 1)
        // Adicionar num ao início da fila
        nums[front] = num
        _size += 1
    }

    /* Enfileirar no fim */
    func pushLast(num: Int) {
        if size() == capacity() {
            print("A fila dupla está cheia")
            return
        }
        // Calcular o índice da posição logo após o último elemento da fila
        let rear = index(i: front + size())
        // Adicionar num ao fim da fila
        nums[rear] = num
        _size += 1
    }

    /* Desenfileirar do início */
    func popFirst() -> Int {
        let num = peekFirst()
        // Avançar o índice do início da fila em uma posição
        front = index(i: front + 1)
        _size -= 1
        return num
    }

    /* Desenfileirar do fim */
    func popLast() -> Int {
        let num = peekLast()
        _size -= 1
        return num
    }

    /* Consultar o elemento do início */
    func peekFirst() -> Int {
        if isEmpty() {
            fatalError("A fila dupla está vazia")
        }
        return nums[front]
    }

    /* Consultar o elemento do fim */
    func peekLast() -> Int {
        if isEmpty() {
            fatalError("A fila dupla está vazia")
        }
        // Calcular o índice do último elemento da fila
        let last = index(i: front + size() - 1)
        return nums[last]
    }

    /* Retornar um vetor para impressão */
    func toArray() -> [Int] {
        // Copiar apenas os elementos que estão na fila dupla
        (front ..< front + size()).map { nums[index(i: $0)] }
    }
}

@main
enum _ArrayDeque {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila dupla */
        let deque = ArrayDeque(capacity: 10)
        deque.pushLast(num: 3)
        deque.pushLast(num: 2)
        deque.pushLast(num: 5)
        print("deque = \(deque.toArray())")

        /* Consultar os elementos do início e do fim */
        let peekFirst = deque.peekFirst()
        print("Elemento do início (peekFirst) = \(peekFirst)")
        let peekLast = deque.peekLast()
        print("Elemento do fim (peekLast) = \(peekLast)")

        /* Enfileirar elementos */
        deque.pushLast(num: 4)
        print("Após enfileirar 4 no fim, deque = \(deque.toArray())")
        deque.pushFirst(num: 1)
        print("Após enfileirar 1 no início, deque = \(deque.toArray())")

        /* Desenfileirar elementos das duas extremidades */
        let popLast = deque.popLast()
        print("Desenfileirado do fim = \(popLast), após a remoção, deque = \(deque.toArray())")
        let popFirst = deque.popFirst()
        print("Desenfileirado do início = \(popFirst), após a remoção, deque = \(deque.toArray())")

        /* Obter o tamanho da fila dupla */
        let size = deque.size()
        print("Tamanho da fila dupla = \(size)")

        /* Verificar se a fila dupla está vazia */
        let isEmpty = deque.isEmpty()
        print("A fila dupla está vazia = \(isEmpty)")
    }
}
