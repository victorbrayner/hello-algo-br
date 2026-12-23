/**
 * File: array_stack.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Pilha implementada com vetor */
class ArrayStack {
    // Inicializar a lista (vetor dinâmico)
    private val stack = mutableListOf<Int>()

    /* Obter o tamanho da pilha */
    fun size(): Int {
        return stack.size
    }

    /* Verificar se a pilha está vazia */
    fun isEmpty(): Boolean {
        return size() == 0
    }

    /* Empilhar um elemento */
    fun push(num: Int) {
        stack.add(num)
    }

    /* Desempilhar o elemento do topo */
    fun pop(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return stack.removeAt(size() - 1)
    }

    /* Consultar o elemento do topo */
    fun peek(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return stack[size() - 1]
    }

    /* Retornar os elementos da lista em um vetor */
    fun toArray(): Array<Any> {
        return stack.toTypedArray()
    }
}

/* Código de teste */
fun main() {
    /* Inicializar a pilha */
    val stack = ArrayStack()

    /* Empilhar elementos */
    stack.push(1)
    stack.push(3)
    stack.push(2)
    stack.push(5)
    stack.push(4)
    println("stack = ${stack.toArray().contentToString()}")

    /* Consultar o elemento do topo */
    val peek = stack.peek()
    println("Elemento do topo (peek) = $peek")

    /* Desempilhar um elemento */
    val pop = stack.pop()
    println("Elemento desempilhado (pop) = $pop, após desempilhar, stack = ${stack.toArray().contentToString()}")

    /* Obter o tamanho da pilha */
    val size = stack.size()
    println("Tamanho da pilha = $size")

    /* Verificar se a pilha está vazia */
    val isEmpty = stack.isEmpty()
    println("A pilha está vazia = $isEmpty")
}