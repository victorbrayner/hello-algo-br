/*
 * File: stack.rs
 * Created Time: 2023-02-05
 * Author: codingonion (coderonion@gmail.com)
 */

use hello_algo_rust::include::print_util;

/* Código de teste */
pub fn main() {
    // Inicializar a pilha
    // Em Rust, recomenda-se usar Vec como pilha
    let mut stack: Vec<i32> = Vec::new();

    // Empilhar elementos
    stack.push(1);
    stack.push(3);
    stack.push(2);
    stack.push(5);
    stack.push(4);
    print!("stack = ");
    print_util::print_array(&stack);

    // Consultar o elemento do topo
    let peek = stack.last().unwrap();
    print!("\nElemento do topo (peek) = {peek}");

    // Desempilhar um elemento
    let pop = stack.pop().unwrap();
    print!("\nElemento desempilhado (pop) = {pop}, após desempilhar, stack = ");
    print_util::print_array(&stack);

    // Obter o tamanho da pilha
    let size = stack.len();
    print!("\nTamanho da pilha = {size}");

    // Verificar se a pilha está vazia
    let is_empty = stack.is_empty();
    print!("\nA pilha está vazia = {is_empty}");
}
