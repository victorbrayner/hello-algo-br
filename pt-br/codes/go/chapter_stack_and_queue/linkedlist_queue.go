// File: linkedlist_queue.go
// Created Time: 2022-11-28
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"container/list"
)

/* Fila implementada com lista encadeada */
type linkedListQueue struct {
	// Usar o pacote padrão list para implementar a fila
	data *list.List
}

/* Inicializar a fila */
func newLinkedListQueue() *linkedListQueue {
	return &linkedListQueue{
		data: list.New(),
	}
}

/* Enfileirar um elemento */
func (s *linkedListQueue) push(value any) {
	s.data.PushBack(value)
}

/* Desenfileirar do início */
func (s *linkedListQueue) pop() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Front()
	s.data.Remove(e)
	return e.Value
}

/* Consultar o elemento do início */
func (s *linkedListQueue) peek() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Front()
	return e.Value
}

/* Obter o tamanho da fila */
func (s *linkedListQueue) size() int {
	return s.data.Len()
}

/* Verificar se a fila está vazia */
func (s *linkedListQueue) isEmpty() bool {
	return s.data.Len() == 0
}

/* Retornar a lista para impressão */
func (s *linkedListQueue) toList() *list.List {
	return s.data
}
