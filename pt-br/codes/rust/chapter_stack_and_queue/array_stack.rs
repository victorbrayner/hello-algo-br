/*
 * File: array_stack.rs
 * Created Time: 2023-02-05
 * Author: WSL0809 (wslzzy@outlook.com), codingonion (coderonion@gmail.com)
 */

use hello_algo_rust::include::print_util;

/* Pilha implementada com vetor */
struct ArrayStack<T> {
    stack: Vec<T>,
}

impl<T> ArrayStack<T> {
    /* Inicializar a pilha */
    fn new() -> ArrayStack<T> {
        ArrayStack::<T> {
            stack: Vec::<T>::new(),
        }
    }

    /* Obter o tamanho da pilha */
    fn size(&self) -> usize {
        self.stack.len()
    }

    /* Verificar se a pilha está vazia */
    fn is_empty(&self) -> bool {
        self.size() == 0
    }

    /* Empilhar um elemento */
    fn push(&mut self, num: T) {
        self.stack.push(num);
    }

    /* Desempilhar o elemento do topo */
    fn pop(&mut self) -> Option<T> {
        self.stack.pop()
    }

    /* Obter uma referência ao elemento do topo da pilha */
    fn peek(&self) -> Option<&T> {
        if self.is_empty() {
            panic!("A pilha está vazia")
        };
        self.stack.last()
    }

    /* Retornar uma referência ao Vec interno */
    fn to_array(&self) -> &Vec<T> {
        &self.stack
    }
}

/* Código de teste */
fn main() {
    // Inicializar a pilha
    let mut stack = ArrayStack::<i32>::new();

    // Empilhar elementos
    stack.push(1);
    stack.push(3);
    stack.push(2);
    stack.push(5);
    stack.push(4);
    print!("stack = ");
    print_util::print_array(stack.to_array());

    //Consultar o elemento do topo
    let peek = stack.peek().unwrap();
    print!("\nElemento do topo (peek) = {}", peek);

    // Desempilhar um elemento
    let pop = stack.pop().unwrap();
    print!("\nElemento desempilhado (pop) = {pop}, após desempilhar, stack = ");
    print_util::print_array(stack.to_array());

    // Obter o tamanho da pilha
    let size = stack.size();
    print!("\nTamanho da pilha = {size}");

    // Verificar se a pilha está vazia
    let is_empty = stack.is_empty();
    print!("\nA pilha está vazia = {is_empty}");
}
