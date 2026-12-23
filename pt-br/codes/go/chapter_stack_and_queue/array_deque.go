// File: array_deque.go
// Created Time: 2023-03-13
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import "fmt"

/* Fila dupla implementada com vetor circular */
type arrayDeque struct {
	nums        []int // Vetor que armazena os elementos da fila dupla
	front       int   // Índice do elemento do início da fila
	queSize     int   // Tamanho da fila dupla
	queCapacity int   // Capacidade da fila dupla (número máximo de elementos)
}

/* Inicializar a fila dupla */
func newArrayDeque(queCapacity int) *arrayDeque {
	return &arrayDeque{
		nums:        make([]int, queCapacity),
		queCapacity: queCapacity,
		front:       0,
		queSize:     0,
	}
}

/* Obter o tamanho da fila dupla */
func (q *arrayDeque) size() int {
	return q.queSize
}

/* Verificar se a fila dupla está vazia */
func (q *arrayDeque) isEmpty() bool {
	return q.queSize == 0
}

/* Calcular o índice no vetor circular */
func (q *arrayDeque) index(i int) int {
	// Com o resto da divisão, ligar o final do vetor ao começo
	// Quando i passa do final do vetor, volta ao começo
	// Quando i passa do começo do vetor, volta ao final
	return (i + q.queCapacity) % q.queCapacity
}

/* Enfileirar no início */
func (q *arrayDeque) pushFirst(num int) {
	if q.queSize == q.queCapacity {
		fmt.Println("A fila dupla está cheia")
		return
	}
	// Mover o índice do início da fila uma posição para a esquerda
	// Com o resto da divisão, front volta ao final do vetor se passar do começo
	q.front = q.index(q.front - 1)
	// Adicionar num ao início da fila
	q.nums[q.front] = num
	q.queSize++
}

/* Enfileirar no fim */
func (q *arrayDeque) pushLast(num int) {
	if q.queSize == q.queCapacity {
		fmt.Println("A fila dupla está cheia")
		return
	}
	// Calcular o índice da posição logo após o último elemento da fila
	rear := q.index(q.front + q.queSize)
	// Adicionar num ao fim da fila
	q.nums[rear] = num
	q.queSize++
}

/* Desenfileirar do início */
func (q *arrayDeque) popFirst() any {
	num := q.peekFirst()
	if num == nil {
		return nil
	}
	// Avançar o índice do início da fila em uma posição
	q.front = q.index(q.front + 1)
	q.queSize--
	return num
}

/* Desenfileirar do fim */
func (q *arrayDeque) popLast() any {
	num := q.peekLast()
	if num == nil {
		return nil
	}
	q.queSize--
	return num
}

/* Consultar o elemento do início */
func (q *arrayDeque) peekFirst() any {
	if q.isEmpty() {
		return nil
	}
	return q.nums[q.front]
}

/* Consultar o elemento do fim */
func (q *arrayDeque) peekLast() any {
	if q.isEmpty() {
		return nil
	}
	// Calcular o índice do último elemento da fila
	last := q.index(q.front + q.queSize - 1)
	return q.nums[last]
}

/* Retornar um slice para impressão */
func (q *arrayDeque) toSlice() []int {
	// Copiar apenas os elementos que estão na fila dupla
	res := make([]int, q.queSize)
	for i, j := 0, q.front; i < q.queSize; i++ {
		res[i] = q.nums[q.index(j)]
		j++
	}
	return res
}
