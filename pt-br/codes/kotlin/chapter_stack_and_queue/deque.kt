/**
 * File: deque.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

import java.util.*

/* Código de teste */
fun main() {
    /* Inicializar a fila dupla */
    val deque = LinkedList<Int>()
    deque.offerLast(3)
    deque.offerLast(2)
    deque.offerLast(5)
    println("deque = $deque")

    /* Consultar os elementos do início e do fim */
    val peekFirst = deque.peekFirst()
    println("Elemento do início (peekFirst) = $peekFirst")
    val peekLast = deque.peekLast()
    println("Elemento do fim (peekLast) = $peekLast")

    /* Enfileirar elementos */
    deque.offerLast(4)
    println("Após enfileirar 4 no fim, deque = $deque")
    deque.offerFirst(1)
    println("Após enfileirar 1 no início, deque = $deque")

    /* Desenfileirar elementos das duas extremidades */
    val popLast = deque.pollLast()
    println("Desenfileirado do fim = $popLast, após a remoção, deque = $deque")
    val popFirst = deque.pollFirst()
    println("Desenfileirado do início = $popFirst, após a remoção, deque = $deque")

    /* Obter o tamanho da fila dupla */
    val size = deque.size
    println("Tamanho da fila dupla = $size")

    /* Verificar se a fila dupla está vazia */
    val isEmpty = deque.isEmpty()
    println("A fila dupla está vazia = $isEmpty")
}