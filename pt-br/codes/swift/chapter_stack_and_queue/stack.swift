/**
 * File: stack.swift
 * Created Time: 2023-01-09
 * Author: nuomi1 (nuomi1@qq.com)
 */

@main
enum Stack {
    /* Código de teste */
    static func main() {
        /* Inicializar a pilha */
        // Swift não tem classe de pilha nativa; usar Array como pilha
        var stack: [Int] = []

        /* Empilhar elementos */
        stack.append(1)
        stack.append(3)
        stack.append(2)
        stack.append(5)
        stack.append(4)
        print("stack = \(stack)")

        /* Consultar o elemento do topo */
        let peek = stack.last!
        print("Elemento do topo (peek) = \(peek)")

        /* Desempilhar um elemento */
        let pop = stack.removeLast()
        print("Elemento desempilhado (pop) = \(pop), após desempilhar, stack = \(stack)")

        /* Obter o tamanho da pilha */
        let size = stack.count
        print("Tamanho da pilha = \(size)")

        /* Verificar se a pilha está vazia */
        let isEmpty = stack.isEmpty
        print("A pilha está vazia = \(isEmpty)")
    }
}
