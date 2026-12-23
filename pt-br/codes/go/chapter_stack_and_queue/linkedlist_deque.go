// File: linkedlist_deque.go
// Created Time: 2022-11-29
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"container/list"
)

/* Fila dupla implementada com lista duplamente encadeada */
type linkedListDeque struct {
	// Usar o pacote padrão list
	data *list.List
}

/* Inicializar a fila dupla */
func newLinkedListDeque() *linkedListDeque {
	return &linkedListDeque{
		data: list.New(),
	}
}

/* Enfileirar no início */
func (s *linkedListDeque) pushFirst(value any) {
	s.data.PushFront(value)
}

/* Enfileirar no fim */
func (s *linkedListDeque) pushLast(value any) {
	s.data.PushBack(value)
}

/* Desenfileirar do início */
func (s *linkedListDeque) popFirst() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Front()
	s.data.Remove(e)
	return e.Value
}

/* Desenfileirar do fim */
func (s *linkedListDeque) popLast() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Back()
	s.data.Remove(e)
	return e.Value
}

/* Consultar o elemento do início */
func (s *linkedListDeque) peekFirst() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Front()
	return e.Value
}

/* Consultar o elemento do fim */
func (s *linkedListDeque) peekLast() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Back()
	return e.Value
}

/* Obter o tamanho da fila dupla */
func (s *linkedListDeque) size() int {
	return s.data.Len()
}

/* Verificar se a fila dupla está vazia */
func (s *linkedListDeque) isEmpty() bool {
	return s.data.Len() == 0
}

/* Retornar a lista para impressão */
func (s *linkedListDeque) toList() *list.List {
	return s.data
}
