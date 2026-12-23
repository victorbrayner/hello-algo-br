/**
 * File: linkedlist_stack.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Pilha implementada com lista encadeada */
class LinkedListStack(
    private var stackPeek: ListNode? = null, // Usar o nó cabeça como topo da pilha
    private var stkSize: Int = 0 // Tamanho da pilha
) {

    /* Obter o tamanho da pilha */
    fun size(): Int {
        return stkSize
    }

    /* Verificar se a pilha está vazia */
    fun isEmpty(): Boolean {
        return size() == 0
    }

    /* Empilhar um elemento */
    fun push(num: Int) {
        val node = ListNode(num)
        node.next = stackPeek
        stackPeek = node
        stkSize++
    }

    /* Desempilhar o elemento do topo */
    fun pop(): Int? {
        val num = peek()
        stackPeek = stackPeek?.next
        stkSize--
        return num
    }

    /* Consultar o elemento do topo */
    fun peek(): Int? {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return stackPeek?._val
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    fun toArray(): IntArray {
        var node = stackPeek
        val res = IntArray(size())
        for (i in res.size - 1 downTo 0) {
            res[i] = node?._val!!
            node = node.next
        }
        return res
    }
}

/* Código de teste */
fun main() {
    /* Inicializar a pilha */
    val stack = LinkedListStack()

    /* Empilhar elementos */
    stack.push(1)
    stack.push(3)
    stack.push(2)
    stack.push(5)
    stack.push(4)
    println("stack = ${stack.toArray().contentToString()}")

    /* Consultar o elemento do topo */
    val peek = stack.peek()!!
    println("Elemento do topo (peek) = $peek")

    /* Desempilhar um elemento */
    val pop = stack.pop()!!
    println("Elemento desempilhado (pop) = $pop, após desempilhar, stack = ${stack.toArray().contentToString()}")

    /* Obter o tamanho da pilha */
    val size = stack.size()
    println("Tamanho da pilha = $size")

    /* Verificar se a pilha está vazia */
    val isEmpty = stack.isEmpty()
    println("A pilha está vazia = $isEmpty")
}