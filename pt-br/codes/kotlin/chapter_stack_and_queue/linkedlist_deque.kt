/**
 * File: linkedlist_deque.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Nó da lista duplamente encadeada */
class ListNode(var _val: Int) {
    // Valor do nó
    var next: ListNode? = null // Referência ao próximo nó
    var prev: ListNode? = null // Referência ao nó anterior
}

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
    private var front: ListNode? = null // Nó cabeça (front)
    private var rear: ListNode? = null // Nó cauda (rear)
    private var queSize: Int = 0 // Tamanho da fila dupla

    /* Obter o tamanho da fila dupla */
    fun size(): Int {
        return queSize
    }

    /* Verificar se a fila dupla está vazia */
    fun isEmpty(): Boolean {
        return size() == 0
    }

    /* Enfileirar em qualquer das extremidades */
    fun push(num: Int, isFront: Boolean) {
        val node = ListNode(num)
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (isEmpty()) {
            rear = node
            front = rear
            // Enfileirar no início
        } else if (isFront) {
            // Adicionar node ao início da lista encadeada
            front?.prev = node
            node.next = front
            front = node // Atualizar o nó cabeça
            // Enfileirar no fim
        } else {
            // Adicionar node ao final da lista encadeada
            rear?.next = node
            node.prev = rear
            rear = node // Atualizar o nó cauda
        }
        queSize++ // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    fun pushFirst(num: Int) {
        push(num, true)
    }

    /* Enfileirar no fim */
    fun pushLast(num: Int) {
        push(num, false)
    }

    /* Desenfileirar de qualquer das extremidades */
    fun pop(isFront: Boolean): Int {
        if (isEmpty()) 
            throw IndexOutOfBoundsException()
        val _val: Int
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (queSize == 1) {
            _val = front!!._val
            front = null
            rear = null
        }
        // Desenfileirar do início
        else if (isFront) {
            _val = front!!._val // Guardar o valor do nó cabeça
            // Remover o nó cabeça
            val fNext = front!!.next
            fNext!!.prev = null
            front!!.next = null
            front = fNext // Atualizar o nó cabeça
            // Desenfileirar do fim
        } else {
            _val = rear!!._val // Guardar o valor do nó cauda
            // Remover o nó cauda
            val rPrev = rear!!.prev
            rPrev!!.next = null
            rear!!.prev = null
            rear = rPrev // Atualizar o nó cauda
        }
        queSize-- // Atualizar o tamanho da fila dupla
        return _val
    }

    /* Desenfileirar do início */
    fun popFirst(): Int {
        return pop(true)
    }

    /* Desenfileirar do fim */
    fun popLast(): Int {
        return pop(false)
    }

    /* Consultar o elemento do início */
    fun peekFirst(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return front!!._val
    }

    /* Consultar o elemento do fim */
    fun peekLast(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return rear!!._val
    }

    /* Retornar um vetor para impressão */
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
    /* Inicializar a fila dupla */
    val deque = LinkedListDeque()
    deque.pushLast(3)
    deque.pushLast(2)
    deque.pushLast(5)
    println("deque = ${deque.toArray().contentToString()}")

    /* Consultar os elementos do início e do fim */
    val peekFirst = deque.peekFirst()
    println("Elemento do início (peekFirst) = $peekFirst")
    val peekLast = deque.peekLast()
    println("Elemento do fim (peekLast) = $peekLast")

    /* Enfileirar elementos */
    deque.pushLast(4)
    println("Após enfileirar 4 no fim, deque = ${deque.toArray().contentToString()}")
    deque.pushFirst(1)
    println("Após enfileirar 1 no início, deque = ${deque.toArray().contentToString()}")

    /* Desenfileirar elementos das duas extremidades */
    val popLast = deque.popLast()
    println("Desenfileirado do fim = ${popLast}, após a remoção, deque = ${deque.toArray().contentToString()}")
    val popFirst = deque.popFirst()
    println("Desenfileirado do início = ${popFirst}, após a remoção, deque = ${deque.toArray().contentToString()}")

    /* Obter o tamanho da fila dupla */
    val size = deque.size()
    println("Tamanho da fila dupla = $size")

    /* Verificar se a fila dupla está vazia */
    val isEmpty = deque.isEmpty()
    println("A fila dupla está vazia = $isEmpty")
}