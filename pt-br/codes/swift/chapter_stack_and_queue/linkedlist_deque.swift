/**
 * File: linkedlist_deque.swift
 * Created Time: 2023-02-22
 * Author: nuomi1 (nuomi1@qq.com)
 */

/* Nó da lista duplamente encadeada */
class ListNode {
    var val: Int // Valor do nó
    var next: ListNode? // Referência ao próximo nó
    weak var prev: ListNode? // Referência ao nó anterior

    init(val: Int) {
        self.val = val
    }
}

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
    private var front: ListNode? // Nó cabeça (front)
    private var rear: ListNode? // Nó cauda (rear)
    private var _size: Int // Tamanho da fila dupla

    init() {
        _size = 0
    }

    /* Obter o tamanho da fila dupla */
    func size() -> Int {
        _size
    }

    /* Verificar se a fila dupla está vazia */
    func isEmpty() -> Bool {
        size() == 0
    }

    /* Enfileirar em qualquer das extremidades */
    private func push(num: Int, isFront: Bool) {
        let node = ListNode(val: num)
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if isEmpty() {
            front = node
            rear = node
        }
        // Enfileirar no início
        else if isFront {
            // Adicionar node ao início da lista encadeada
            front?.prev = node
            node.next = front
            front = node // Atualizar o nó cabeça
        }
        // Enfileirar no fim
        else {
            // Adicionar node ao final da lista encadeada
            rear?.next = node
            node.prev = rear
            rear = node // Atualizar o nó cauda
        }
        _size += 1 // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    func pushFirst(num: Int) {
        push(num: num, isFront: true)
    }

    /* Enfileirar no fim */
    func pushLast(num: Int) {
        push(num: num, isFront: false)
    }

    /* Desenfileirar de qualquer das extremidades */
    private func pop(isFront: Bool) -> Int {
        if isEmpty() {
            fatalError("A fila dupla está vazia")
        }
        let val: Int
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if _size == 1 {
            val = front!.val
            front = nil
            rear = nil
        }
        // Desenfileirar do início
        else if isFront {
            val = front!.val // Guardar o valor do nó cabeça
            // Remover o nó cabeça
            let fNext = front?.next
            fNext?.prev = nil
            front?.next = nil
            front = fNext // Atualizar o nó cabeça
        }
        // Desenfileirar do fim
        else {
            val = rear!.val // Guardar o valor do nó cauda
            // Remover o nó cauda
            let rPrev = rear?.prev
            rPrev?.next = nil
            rear?.prev = nil
            rear = rPrev // Atualizar o nó cauda
        }
        _size -= 1 // Atualizar o tamanho da fila dupla
        return val
    }

    /* Desenfileirar do início */
    func popFirst() -> Int {
        pop(isFront: true)
    }

    /* Desenfileirar do fim */
    func popLast() -> Int {
        pop(isFront: false)
    }

    /* Consultar o elemento do início */
    func peekFirst() -> Int {
        if isEmpty() {
            fatalError("A fila dupla está vazia")
        }
        return front!.val
    }

    /* Consultar o elemento do fim */
    func peekLast() -> Int {
        if isEmpty() {
            fatalError("A fila dupla está vazia")
        }
        return rear!.val
    }

    /* Retornar um vetor para impressão */
    func toArray() -> [Int] {
        var node = front
        var res = Array(repeating: 0, count: size())
        for i in res.indices {
            res[i] = node!.val
            node = node?.next
        }
        return res
    }
}

@main
enum _LinkedListDeque {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila dupla */
        let deque = LinkedListDeque()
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
