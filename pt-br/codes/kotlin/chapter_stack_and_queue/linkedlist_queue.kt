/**
 * File: linkedlist_queue.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Fila implementada com lista encadeada */
class LinkedListQueue(
    // front aponta para o nó cabeça e rear, para o nó cauda
    private var front: ListNode? = null,
    private var rear: ListNode? = null,
    private var queSize: Int = 0
) {

    /* Obter o tamanho da fila */
    fun size(): Int {
        return queSize
    }

    /* Verificar se a fila está vazia */
    fun isEmpty(): Boolean {
        return size() == 0
    }

    /* Enfileirar um elemento */
    fun push(num: Int) {
        // Adicionar um nó com num depois do nó cauda
        val node = ListNode(num)
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if (front == null) {
            front = node
            rear = node
            // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        } else {
            rear?.next = node
            rear = node
        }
        queSize++
    }

    /* Desenfileirar do início */
    fun pop(): Int {
        val num = peek()
        // Remover o nó cabeça
        front = front?.next
        queSize--
        return num
    }

    /* Consultar o elemento do início */
    fun peek(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return front!!._val
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    fun toArray(): IntArray {
        var node = front
        val res = IntArray(size())
        for (i in res.indices) {
            res[i] = node!!._val
            node = node.next
        }
        return res
    }
}

/* Código de teste */
fun main() {
    /* Inicializar a fila */
    val queue = LinkedListQueue()

    /* Enfileirar elementos */
    queue.push(1)
    queue.push(3)
    queue.push(2)
    queue.push(5)
    queue.push(4)
    println("queue = ${queue.toArray().contentToString()}")

    /* Consultar o elemento do início */
    val peek = queue.peek()
    println("Elemento do início (peek) = $peek")

    /* Desenfileirar um elemento */
    val pop = queue.pop()
    println("Elemento desenfileirado (pop) = $pop, após desenfileirar, queue = ${queue.toArray().contentToString()}")

    /* Obter o tamanho da fila */
    val size = queue.size()
    println("Tamanho da fila = $size")

    /* Verificar se a fila está vazia */
    val isEmpty = queue.isEmpty()
    println("A fila está vazia = $isEmpty")
}