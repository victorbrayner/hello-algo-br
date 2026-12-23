// File: array_stack.go
// Created Time: 2022-11-26
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

/* Pilha implementada com vetor */
type arrayStack struct {
	data []int // Elementos da pilha
}

/* Inicializar a pilha */
func newArrayStack() *arrayStack {
	return &arrayStack{
		// Definir o tamanho da pilha como 0 e a capacidade como 16
		data: make([]int, 0, 16),
	}
}

/* Obter o tamanho da pilha */
func (s *arrayStack) size() int {
	return len(s.data)
}

/* Verificar se a pilha está vazia */
func (s *arrayStack) isEmpty() bool {
	return s.size() == 0
}

/* Empilhar um elemento */
func (s *arrayStack) push(v int) {
	// O slice cresce automaticamente quando necessário
	s.data = append(s.data, v)
}

/* Desempilhar o elemento do topo */
func (s *arrayStack) pop() any {
	val := s.peek()
	s.data = s.data[:len(s.data)-1]
	return val
}

/* Consultar o elemento do topo */
func (s *arrayStack) peek() any {
	if s.isEmpty() {
		return nil
	}
	val := s.data[len(s.data)-1]
	return val
}

/* Retornar um slice para impressão */
func (s *arrayStack) toSlice() []int {
	return s.data
}
