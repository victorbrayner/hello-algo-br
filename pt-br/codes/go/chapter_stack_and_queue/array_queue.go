// File: array_queue.go
// Created Time: 2022-11-28
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

/* Fila implementada com vetor circular */
type arrayQueue struct {
	nums        []int // Vetor que armazena os elementos da fila
	front       int   // Índice do elemento do início da fila
	queSize     int   // Tamanho da fila
	queCapacity int   // Capacidade da fila (número máximo de elementos)
}

/* Inicializar a fila */
func newArrayQueue(queCapacity int) *arrayQueue {
	return &arrayQueue{
		nums:        make([]int, queCapacity),
		queCapacity: queCapacity,
		front:       0,
		queSize:     0,
	}
}

/* Obter o tamanho da fila */
func (q *arrayQueue) size() int {
	return q.queSize
}

/* Verificar se a fila está vazia */
func (q *arrayQueue) isEmpty() bool {
	return q.queSize == 0
}

/* Enfileirar um elemento */
func (q *arrayQueue) push(num int) {
	// A fila está cheia quando queSize == queCapacity
	if q.queSize == q.queCapacity {
		return
	}
	// Calcular o índice da posição logo após o último elemento da fila
	// Com o resto da divisão, rear volta ao começo do vetor se passar do final
	rear := (q.front + q.queSize) % q.queCapacity
	// Adicionar num ao fim da fila
	q.nums[rear] = num
	q.queSize++
}

/* Desenfileirar do início */
func (q *arrayQueue) pop() any {
	num := q.peek()
	if num == nil {
		return nil
	}

	// Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
	q.front = (q.front + 1) % q.queCapacity
	q.queSize--
	return num
}

/* Consultar o elemento do início */
func (q *arrayQueue) peek() any {
	if q.isEmpty() {
		return nil
	}
	return q.nums[q.front]
}

/* Retornar um slice para impressão */
func (q *arrayQueue) toSlice() []int {
	rear := (q.front + q.queSize)
	if rear >= q.queCapacity {
		rear %= q.queCapacity
		return append(q.nums[q.front:], q.nums[:rear]...)
	}
	return q.nums[q.front:rear]
}
