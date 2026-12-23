/**
 * File: linkedlist_stack.swift
 * Created Time: 2023-01-09
 * Author: nuomi1 (nuomi1@qq.com)
 */

import utils

/* Pilha implementada com lista encadeada */
class LinkedListStack {
    private var _peek: ListNode? // Usar o nó cabeça como topo da pilha
    private var _size: Int // Tamanho da pilha

    init() {
        _size = 0
    }

    /* Obter o tamanho da pilha */
    func size() -> Int {
        _size
    }

    /* Verificar se a pilha está vazia */
    func isEmpty() -> Bool {
        size() == 0
    }

    /* Empilhar um elemento */
    func push(num: Int) {
        let node = ListNode(x: num)
        node.next = _peek
        _peek = node
        _size += 1
    }

    /* Desempilhar o elemento do topo */
    @discardableResult
    func pop() -> Int {
        let num = peek()
        _peek = _peek?.next
        _size -= 1
        return num
    }

    /* Consultar o elemento do topo */
    func peek() -> Int {
        if isEmpty() {
            fatalError("A pilha está vazia")
        }
        return _peek!.val
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    func toArray() -> [Int] {
        var node = _peek
        var res = Array(repeating: 0, count: size())
        for i in res.indices.reversed() {
            res[i] = node!.val
            node = node?.next
        }
        return res
    }
}

@main
enum _LinkedListStack {
    /* Código de teste */
    static func main() {
        /* Inicializar a pilha */
        let stack = LinkedListStack()

        /* Empilhar elementos */
        stack.push(num: 1)
        stack.push(num: 3)
        stack.push(num: 2)
        stack.push(num: 5)
        stack.push(num: 4)
        print("stack = \(stack.toArray())")

        /* Consultar o elemento do topo */
        let peek = stack.peek()
        print("Elemento do topo (peek) = \(peek)")

        /* Desempilhar um elemento */
        let pop = stack.pop()
        print("Elemento desempilhado (pop) = \(pop), após desempilhar, stack = \(stack.toArray())")

        /* Obter o tamanho da pilha */
        let size = stack.size()
        print("Tamanho da pilha = \(size)")

        /* Verificar se a pilha está vazia */
        let isEmpty = stack.isEmpty()
        print("A pilha está vazia = \(isEmpty)")
    }
}
