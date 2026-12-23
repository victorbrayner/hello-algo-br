/**
 * File: linkedlist_queue.swift
 * Created Time: 2023-01-11
 * Author: nuomi1 (nuomi1@qq.com)
 */

import utils

/* Fila implementada com lista encadeada */
class LinkedListQueue {
    private var front: ListNode? // Nó cabeça
    private var rear: ListNode? // Nó cauda
    private var _size: Int

    init() {
        _size = 0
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
        // Adicionar um nó com num depois do nó cauda
        let node = ListNode(x: num)
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if front == nil {
            front = node
            rear = node
        }
        // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        else {
            rear?.next = node
            rear = node
        }
        _size += 1
    }

    /* Desenfileirar do início */
    @discardableResult
    func pop() -> Int {
        let num = peek()
        // Remover o nó cabeça
        front = front?.next
        _size -= 1
        return num
    }

    /* Consultar o elemento do início */
    func peek() -> Int {
        if isEmpty() {
            fatalError("A fila está vazia")
        }
        return front!.val
    }

    /* Retornar os elementos da lista encadeada em um vetor */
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
enum _LinkedListQueue {
    /* Código de teste */
    static func main() {
        /* Inicializar a fila */
        let queue = LinkedListQueue()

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
    }
}
