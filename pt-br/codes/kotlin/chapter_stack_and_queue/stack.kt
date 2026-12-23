/**
 * File: stack.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

import java.util.*

/* Código de teste */
fun main() {
    /* Inicializar a pilha */
    val stack = Stack<Int>()

    /* Empilhar elementos */
    stack.push(1)
    stack.push(3)
    stack.push(2)
    stack.push(5)
    stack.push(4)
    println("stack = $stack")

    /* Consultar o elemento do topo */
    val peek = stack.peek()
    println("Elemento do topo (peek) = $peek")

    /* Desempilhar um elemento */
    val pop = stack.pop()
    println("Elemento desempilhado (pop) = $pop, após desempilhar, stack = $stack")

    /* Obter o tamanho da pilha */
    val size = stack.size
    println("Tamanho da pilha = $size")

    /* Verificar se a pilha está vazia */
    val isEmpty = stack.isEmpty()
    println("A pilha está vazia = $isEmpty")
}