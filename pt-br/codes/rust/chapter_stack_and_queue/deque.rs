/*
 * File: deque.rs
 * Created Time: 2023-02-05
 * Author: codingonion (coderonion@gmail.com), xBLACKICEx (xBLACKICEx@outlook.com)
 */

use hello_algo_rust::include::print_util;
use std::collections::VecDeque;

/* Código de teste */
pub fn main() {
    // Inicializar a fila dupla
    let mut deque: VecDeque<i32> = VecDeque::new();
    deque.push_back(3);
    deque.push_back(2);
    deque.push_back(5);
    print!("deque = ");
    print_util::print_queue(&deque);

    // Consultar os elementos do início e do fim
    let peek_first = deque.front().unwrap();
    print!("\nElemento do início (peek_first) = {peek_first}");
    let peek_last = deque.back().unwrap();
    print!("\nElemento do fim (peek_last) = {peek_last}");

    /* Enfileirar elementos */
    deque.push_back(4);
    print!("\nApós enfileirar 4 no fim, deque = ");
    print_util::print_queue(&deque);
    deque.push_front(1);
    print!("\nApós enfileirar 1 no início, deque = ");
    print_util::print_queue(&deque);

    // Desenfileirar elementos das duas extremidades
    let pop_last = deque.pop_back().unwrap();
    print!("\nDesenfileirado do fim = {pop_last}, após a remoção, deque = ");
    print_util::print_queue(&deque);
    let pop_first = deque.pop_front().unwrap();
    print!("\nDesenfileirado do início = {pop_first}, após a remoção, deque = ");
    print_util::print_queue(&deque);

    // Obter o tamanho da fila dupla
    let size = deque.len();
    print!("\nTamanho da fila dupla = {size}");

    // Verificar se a fila dupla está vazia
    let is_empty = deque.is_empty();
    print!("\nA fila dupla está vazia = {is_empty}");
}
