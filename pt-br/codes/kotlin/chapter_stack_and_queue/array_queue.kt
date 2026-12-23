/**
 * File: array_queue.kt
 * Created Time: 2024-01-25
 * Author: curtishd (1023632660@qq.com)
 */

package chapter_stack_and_queue

/* Fila implementada com vetor circular */
class ArrayQueue(capacity: Int) {
    private val nums: IntArray = IntArray(capacity) // Vetor que armazena os elementos da fila
    private var front: Int = 0 // Índice do elemento do início da fila
    private var queSize: Int = 0 // Tamanho da fila

    /* Obter a capacidade da fila */
    fun capacity(): Int {
        return nums.size
    }

    /* Obter o tamanho da fila */
    fun size(): Int {
        return queSize
    }

    /* Verificar se a fila está vazia */
    fun isEmpty(): Boolean {
        return queSize == 0
    }

    /* Enfileirar um elemento */
    fun push(num: Int) {
        if (queSize == capacity()) {
            println("A fila está cheia")
            return
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        val rear = (front + queSize) % capacity()
        // Adicionar num ao fim da fila
        nums[rear] = num
        queSize++
    }

    /* Desenfileirar do início */
    fun pop(): Int {
        val num = peek()
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        front = (front + 1) % capacity()
        queSize--
        return num
    }

    /* Consultar o elemento do início */
    fun peek(): Int {
        if (isEmpty()) throw IndexOutOfBoundsException()
        return nums[front]
    }

    /* Retornar os elementos da fila em um vetor */
    fun toArray(): IntArray {
        // Copiar apenas os elementos que estão na fila
        val res = IntArray(queSize)
        var i = 0
        var j = front
        while (i < queSize) {
            res[i] = nums[j % capacity()]
            i++
            j++
        }
        return res
    }
}

/* Código de teste */
fun main() {
    /* Inicializar a fila */
    val capacity = 10
    val queue = ArrayQueue(capacity)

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
    println("Elemento desenfileirado (pop) = ${pop}, após desenfileirar, queue = ${queue.toArray().contentToString()}")

    /* Obter o tamanho da fila */
    val size = queue.size()
    println("Tamanho da fila = $size")

    /* Verificar se a fila está vazia */
    val isEmpty = queue.isEmpty()
    println("A fila está vazia = $isEmpty")

    /* Testar o vetor circular */
    for (i in 0..9) {
        queue.push(i)
        queue.pop()
        println("Após a rodada de enfileirar e desenfileirar nº $i, queue = ${queue.toArray().contentToString()}")
    }
}