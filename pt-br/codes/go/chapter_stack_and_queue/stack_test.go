// File: stack_test.go
// Created Time: 2022-11-28
// Author: Reanon (793584285@qq.com)

package chapter_stack_and_queue

import (
	"fmt"
	"testing"

	. "github.com/krahets/hello-algo/pkg"
)

func TestStack(t *testing.T) {
	/* Inicializar a pilha */
	// Em Go, recomenda-se usar um slice como pilha
	var stack []int

	/* Empilhar elementos */
	stack = append(stack, 1)
	stack = append(stack, 3)
	stack = append(stack, 2)
	stack = append(stack, 5)
	stack = append(stack, 4)
	fmt.Print("stack = ")
	PrintSlice(stack)

	/* Consultar o elemento do topo */
	peek := stack[len(stack)-1]
	fmt.Println("Elemento do topo (peek) =", peek)

	/* Desempilhar um elemento */
	pop := stack[len(stack)-1]
	stack = stack[:len(stack)-1]
	fmt.Print("Elemento desempilhado (pop) = ", pop, ", após desempilhar, stack = ")
	PrintSlice(stack)

	/* Obter o tamanho da pilha */
	size := len(stack)
	fmt.Println("Tamanho da pilha =", size)

	/* Verificar se a pilha está vazia */
	isEmpty := len(stack) == 0
	fmt.Println("A pilha está vazia =", isEmpty)
}

func TestArrayStack(t *testing.T) {
	// Inicializar a pilha
	stack := newArrayStack()

	// Empilhar elementos
	stack.push(1)
	stack.push(3)
	stack.push(2)
	stack.push(5)
	stack.push(4)
	fmt.Print("stack = ")
	PrintSlice(stack.toSlice())

	// Consultar o elemento do topo
	peek := stack.peek()
	fmt.Println("Elemento do topo (peek) =", peek)

	// Desempilhar um elemento
	pop := stack.pop()
	fmt.Print("Elemento desempilhado (pop) = ", pop, ", após desempilhar, stack = ")
	PrintSlice(stack.toSlice())

	// Obter o tamanho da pilha
	size := stack.size()
	fmt.Println("Tamanho da pilha =", size)

	// Verificar se a pilha está vazia
	isEmpty := stack.isEmpty()
	fmt.Println("A pilha está vazia =", isEmpty)
}

func TestLinkedListStack(t *testing.T) {
	// Inicializar a pilha
	stack := newLinkedListStack()
	// Empilhar elementos
	stack.push(1)
	stack.push(3)
	stack.push(2)
	stack.push(5)
	stack.push(4)
	fmt.Print("stack = ")
	PrintList(stack.toList())

	// Consultar o elemento do topo
	peek := stack.peek()
	fmt.Println("Elemento do topo (peek) =", peek)

	// Desempilhar um elemento
	pop := stack.pop()
	fmt.Print("Elemento desempilhado (pop) = ", pop, ", após desempilhar, stack = ")
	PrintList(stack.toList())

	// Obter o tamanho da pilha
	size := stack.size()
	fmt.Println("Tamanho da pilha =", size)

	// Verificar se a pilha está vazia
	isEmpty := stack.isEmpty()
	fmt.Println("A pilha está vazia =", isEmpty)
}

// BenchmarkArrayStack levou 8 ns/op em um Mac com M1 Pro
func BenchmarkArrayStack(b *testing.B) {
	stack := newArrayStack()
	// Usar b.N como número de iterações
	for i := 0; i < b.N; i++ {
		stack.push(777)
	}
	for i := 0; i < b.N; i++ {
		stack.pop()
	}
}

// BenchmarkLinkedListStack levou 65.02 ns/op em um Mac com M1 Pro
func BenchmarkLinkedListStack(b *testing.B) {
	stack := newLinkedListStack()
	// Usar b.N como número de iterações
	for i := 0; i < b.N; i++ {
		stack.push(777)
	}
	for i := 0; i < b.N; i++ {
		stack.pop()
	}
}
