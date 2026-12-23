/**
 * File: array_deque.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Fila dupla implementada com vetor circular */
/* Construtor */
class ArrayDeque(capacity: Int) {
    private var nums: IntArray = IntArray(capacity) // Vetor que armazena os elementos da fila dupla
    private var front: Int = 0 // Índice do elemento do início da fila
    private var queSize: Int = 0 // Tamanho da fila dupla

    /* Obter a capacidade da fila dupla */
    fun capacity(): Int {
        return nums.size
    }

    /* Obter o tamanho da fila dupla */
    fun size(): Int {
        return queSize
    }

    /* Verificar se a fila dupla está vazia */
    fun isEmpty(): Boolean {
        return queSize == 0
    }

    /* Calcular o índice no vetor circular */
    private fun index(i: Int): Int {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        return (i + capacity()) % capacity()
    }

    /* Enfileirar no início */
    fun pushFirst(num: Int) {
        if (queSize == capacity()) {
            println("A fila dupla está cheia")
            return
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        front = index(front - 1)
        // Adicionar num ao início da fila
        nums[front] = num
        queSize++
    }

    /* Enfileirar no fim */
    fun pushLast(num: Int) {
        if (queSize == capacity()) {
            println("A fila dupla está cheia")
            return
        }
        // Calcular o índice da posição logo após o último elemento da fila
        val rear = index(front + queSize)
        // Adicionar num ao fim da fila
        nums[rear] = num
        queSize++
    }

    /* Desenfileirar do início */
    fun popFirst(): Int {
        val num = peekFirst()
        // Avançar o índice do início da fila em uma posição
        front = index(front + 1)
        queSize--
        return num
    }

    /* Desenfileirar do fim */
    fun popLast(): Int {
        val num = peekLast()
        queSize--
        return num
    }

    /* Consultar o elemento do início */
    fun peekFirst(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return nums[front]
    }

    /* Consultar o elemento do fim */
    fun peekLast(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        // Calcular o índice do último elemento da fila
        val last = index(front + queSize - 1)
        return nums[last]
    }

    /* Retornar um vetor para impressão */
    fun toArray(): IntArray {
        // Copiar apenas os elementos que estão na fila dupla
        val res = IntArray(queSize)
        var i = 0
        var j = front
        while (i < queSize) {
            res[i] = nums[index(j)]
            i++
            j++
        }
        return res
    }
}

/* Código de teste */
fun main() {
    /* Inicializar a fila dupla */
    val deque = ArrayDeque(10)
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