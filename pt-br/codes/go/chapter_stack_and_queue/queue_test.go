// File: queue_test.go
// Created Time: 2022-11-28
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"container/list"
	"fmt"
	"testing"

	. "github.com/krahets/hello-algo/pkg"
)

func TestQueue(t *testing.T) {
	/* Inicializar a fila */
	// Em Go, usar list.List como fila
	queue := list.New()

	/* Enfileirar elementos */
	queue.PushBack(1)
	queue.PushBack(3)
	queue.PushBack(2)
	queue.PushBack(5)
	queue.PushBack(4)
	fmt.Print("queue = ")
	PrintList(queue)

	/* Consultar o elemento do início */
	peek := queue.Front()
	fmt.Println("Elemento do início (peek) =", peek.Value)

	/* Desenfileirar um elemento */
	pop := queue.Front()
	queue.Remove(pop)
	fmt.Print("Elemento desenfileirado (pop) = ", pop.Value, ", após desenfileirar, queue = ")
	PrintList(queue)

	/* Obter o tamanho da fila */
	size := queue.Len()
	fmt.Println("Tamanho da fila =", size)

	/* Verificar se a fila está vazia */
	isEmpty := queue.Len() == 0
	fmt.Println("A fila está vazia =", isEmpty)
}

func TestArrayQueue(t *testing.T) {

	// Inicializar a fila usando a interface comum de fila
	capacity := 10
	queue := newArrayQueue(capacity)
	if queue.pop() != nil {
		t.Errorf("want:%v,got:%v", nil, queue.pop())
	}

	// Enfileirar elementos
	queue.push(1)
	queue.push(3)
	queue.push(2)
	queue.push(5)
	queue.push(4)
	fmt.Print("queue = ")
	PrintSlice(queue.toSlice())

	// Consultar o elemento do início
	peek := queue.peek()
	fmt.Println("Elemento do início (peek) =", peek)

	// Desenfileirar um elemento
	pop := queue.pop()
	fmt.Print("Elemento desenfileirado (pop) = ", pop, ", após desenfileirar, queue = ")
	PrintSlice(queue.toSlice())

	// Obter o tamanho da fila
	size := queue.size()
	fmt.Println("Tamanho da fila =", size)

	// Verificar se a fila está vazia
	isEmpty := queue.isEmpty()
	fmt.Println("A fila está vazia =", isEmpty)

	/* Testar o vetor circular */
	for i := 0; i < 10; i++ {
		queue.push(i)
		queue.pop()
		fmt.Print("Após a rodada ", i, " de enfileirar e desenfileirar, queue = ")
		PrintSlice(queue.toSlice())
	}
}

func TestLinkedListQueue(t *testing.T) {
	// Inicializar a fila
	queue := newLinkedListQueue()

	// Enfileirar elementos
	queue.push(1)
	queue.push(3)
	queue.push(2)
	queue.push(5)
	queue.push(4)
	fmt.Print("queue = ")
	PrintList(queue.toList())

	// Consultar o elemento do início
	peek := queue.peek()
	fmt.Println("Elemento do início (peek) =", peek)

	// Desenfileirar um elemento
	pop := queue.pop()
	fmt.Print("Elemento desenfileirado (pop) = ", pop, ", após desenfileirar, queue = ")
	PrintList(queue.toList())

	// Obter o tamanho da fila
	size := queue.size()
	fmt.Println("Tamanho da fila =", size)

	// Verificar se a fila está vazia
	isEmpty := queue.isEmpty()
	fmt.Println("A fila está vazia =", isEmpty)
}

// BenchmarkArrayQueue levou 8 ns/op em um Mac com M1 Pro
func BenchmarkArrayQueue(b *testing.B) {
	capacity := 1000
	queue := newArrayQueue(capacity)
	// Usar b.N como número de iterações
	for i := 0; i < b.N; i++ {
		queue.push(777)
	}
	for i := 0; i < b.N; i++ {
		queue.pop()
	}
}

// BenchmarkLinkedQueue levou 62.66 ns/op em um Mac com M1 Pro
func BenchmarkLinkedQueue(b *testing.B) {
	queue := newLinkedListQueue()
	// Usar b.N como número de iterações
	for i := 0; i < b.N; i++ {
		queue.push(777)
	}
	for i := 0; i < b.N; i++ {
		queue.pop()
	}
}
