/**
 * File: array_stack.swift
 * Created Time: 2023-01-09
 * Author: nuomi1 (nuomi1@qq.com)
 */

/* Pilha implementada com vetor */
class ArrayStack {
    private var stack: [Int]

    init() {
        // Inicializar o vetor dinâmico
        stack = []
    }

    /* Obter o tamanho da pilha */
    func size() -> Int {
        stack.count
    }

    /* Verificar se a pilha está vazia */
    func isEmpty() -> Bool {
        stack.isEmpty
    }

    /* Empilhar um elemento */
    func push(num: Int) {
        stack.append(num)
    }

    /* Desempilhar o elemento do topo */
    @discardableResult
    func pop() -> Int {
        if isEmpty() {
            fatalError("A pilha está vazia")
        }
        return stack.removeLast()
    }

    /* Consultar o elemento do topo */
    func peek() -> Int {
        if isEmpty() {
            fatalError("A pilha está vazia")
        }
        return stack.last!
    }

    /* Retornar o vetor interno da pilha */
    func toArray() -> [Int] {
        stack
    }
}

@main
enum _ArrayStack {
    /* Código de teste */
    static func main() {
        /* Inicializar a pilha */
        let stack = ArrayStack()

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
