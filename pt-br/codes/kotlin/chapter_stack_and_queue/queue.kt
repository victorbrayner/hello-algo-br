/**
 * File: queue.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

import java.util.*

/* Código de teste */
fun main() {
    /* Inicializar a fila */
    val queue = LinkedList<Int>()

    /* Enfileirar elementos */
    queue.offer(1)
    queue.offer(3)
    queue.offer(2)
    queue.offer(5)
    queue.offer(4)
    println("queue = $queue")

    /* Consultar o elemento do início */
    val peek = queue.peek()
    println("Elemento do início (peek) = $peek")

    /* Desenfileirar um elemento */
    val pop = queue.poll()
    println("Elemento desenfileirado (pop) = $pop, após desenfileirar, queue = $queue")

    /* Obter o tamanho da fila */
    val size = queue.size
    println("Tamanho da fila = $size")

    /* Verificar se a fila está vazia */
    val isEmpty = queue.isEmpty()
    println("A fila está vazia = $isEmpty")
}