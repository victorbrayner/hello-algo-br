// File: linkedlist_stack.go
// Created Time: 2022-11-28
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"container/list"
)

/* Pilha implementada com lista encadeada */
type linkedListStack struct {
	// Usar o pacote padrão list para implementar a pilha
	data *list.List
}

/* Inicializar a pilha */
func newLinkedListStack() *linkedListStack {
	return &linkedListStack{
		data: list.New(),
	}
}

/* Empilhar um elemento */
func (s *linkedListStack) push(value int) {
	s.data.PushBack(value)
}

/* Desempilhar o elemento do topo */
func (s *linkedListStack) pop() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Back()
	s.data.Remove(e)
	return e.Value
}

/* Consultar o elemento do topo */
func (s *linkedListStack) peek() any {
	if s.isEmpty() {
		return nil
	}
	e := s.data.Back()
	return e.Value
}

/* Obter o tamanho da pilha */
func (s *linkedListStack) size() int {
	return s.data.Len()
}

/* Verificar se a pilha está vazia */
func (s *linkedListStack) isEmpty() bool {
	return s.data.Len() == 0
}

/* Retornar a lista para impressão */
func (s *linkedListStack) toList() *list.List {
	return s.data
}
