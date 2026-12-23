// File: deque_test.go
// Created Time: 2022-11-29
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"container/list"
	"fmt"
	"testing"

	. "github.com/krahets/hello-algo/pkg"
)

func TestDeque(t *testing.T) {
	/* Inicializar a fila dupla */
	// Em Go, usar list.List como fila dupla
	deque := list.New()

	/* Enfileirar elementos */
	deque.PushBack(2)
	deque.PushBack(5)
	deque.PushBack(4)
	deque.PushFront(3)
	deque.PushFront(1)
	fmt.Print("deque = ")
	PrintList(deque)

	/* Consultar os elementos do início e do fim */
	front := deque.Front()
	fmt.Println("Elemento do início (front) =", front.Value)
	rear := deque.Back()
	fmt.Println("Elemento do fim (rear) =", rear.Value)

	/* Desenfileirar elementos das duas extremidades */
	deque.Remove(front)
	fmt.Print("Desenfileirado do início (front) = ", front.Value, ", após a remoção, deque = ")
	PrintList(deque)
	deque.Remove(rear)
	fmt.Print("Desenfileirado do fim (rear) = ", rear.Value, ", após a remoção, deque = ")
	PrintList(deque)

	/* Obter o tamanho da fila dupla */
	size := deque.Len()
	fmt.Println("Tamanho da fila dupla =", size)

	/* Verificar se a fila dupla está vazia */
	isEmpty := deque.Len() == 0
	fmt.Println("A fila dupla está vazia =", isEmpty)
}

func TestArrayDeque(t *testing.T) {
	/* Inicializar a fila dupla */
	deque := newArrayDeque(16)

	/* Enfileirar elementos */
	deque.pushLast(3)
	deque.pushLast(2)
	deque.pushLast(5)
	fmt.Print("deque = ")
	PrintSlice(deque.toSlice())

	/* Consultar os elementos do início e do fim */
	peekFirst := deque.peekFirst()
	fmt.Println("Elemento do início (peekFirst) =", peekFirst)
	peekLast := deque.peekLast()
	fmt.Println("Elemento do fim (peekLast) =", peekLast)

	/* Enfileirar elementos */
	deque.pushLast(4)
	fmt.Print("Após enfileirar 4 no fim, deque = ")
	PrintSlice(deque.toSlice())
	deque.pushFirst(1)
	fmt.Print("Após enfileirar 1 no início, deque = ")
	PrintSlice(deque.toSlice())

	/* Desenfileirar elementos das duas extremidades */
	popFirst := deque.popFirst()
	fmt.Print("Desenfileirado do início (popFirst) = ", popFirst, ", após a remoção, deque = ")
	PrintSlice(deque.toSlice())
	popLast := deque.popLast()
	fmt.Print("Desenfileirado do fim (popLast) = ", popLast, ", após a remoção, deque = ")
	PrintSlice(deque.toSlice())

	/* Obter o tamanho da fila dupla */
	size := deque.size()
	fmt.Println("Tamanho da fila dupla =", size)

	/* Verificar se a fila dupla está vazia */
	isEmpty := deque.isEmpty()
	fmt.Println("A fila dupla está vazia =", isEmpty)
}

func TestLinkedListDeque(t *testing.T) {
	// Inicializar a fila dupla
	deque := newLinkedListDeque()

	// Enfileirar elementos
	deque.pushLast(2)
	deque.pushLast(5)
	deque.pushLast(4)
	deque.pushFirst(3)
	deque.pushFirst(1)
	fmt.Print("deque = ")
	PrintList(deque.toList())

	// Consultar o elemento do início
	front := deque.peekFirst()
	fmt.Println("Elemento do início (front) =", front)
	rear := deque.peekLast()
	fmt.Println("Elemento do fim (rear) =", rear)

	// Desenfileirar elementos das duas extremidades
	popFirst := deque.popFirst()
	fmt.Print("Desenfileirado do início (popFirst) = ", popFirst, ", após a remoção, deque = ")
	PrintList(deque.toList())
	popLast := deque.popLast()
	fmt.Print("Desenfileirado do fim (popLast) = ", popLast, ", após a remoção, deque = ")
	PrintList(deque.toList())

	// Obter o tamanho da fila dupla
	size := deque.size()
	fmt.Println("Tamanho da fila dupla =", size)

	// Verificar se a fila dupla está vazia
	isEmpty := deque.isEmpty()
	fmt.Println("A fila dupla está vazia =", isEmpty)
}

// BenchmarkLinkedListDeque levou 67.92 ns/op em um Mac com M1 Pro
func BenchmarkLinkedListDeque(b *testing.B) {
	deque := newLinkedListDeque()
	// Usar b.N como número de iterações
	for i := 0; i < b.N; i++ {
		deque.pushLast(777)
	}
	for i := 0; i < b.N; i++ {
		deque.popFirst()
	}
}
