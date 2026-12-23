/*
 * File: queue.rs
 * Created Time: 2023-02-05
 * Author: codingonion (coderonion@gmail.com), xBLACKICEx (xBLACKICEx@outlook.com)
 */

use hello_algo_rust::include::print_util;

use std::collections::VecDeque;

/* Código de teste */
pub fn main() {
    // Inicializar a fila
    let mut queue: VecDeque<i32> = VecDeque::new();

    // Enfileirar elementos
    queue.push_back(1);
    queue.push_back(3);
    queue.push_back(2);
    queue.push_back(5);
    queue.push_back(4);
    print!("queue = ");
    print_util::print_queue(&queue);

    // Consultar o elemento do início
    let peek = queue.front().unwrap();
    println!("\nElemento do início (peek) = {peek}");

    // Desenfileirar um elemento
    let pop = queue.pop_front().unwrap();
    print!("Elemento desenfileirado (pop) = {pop}, após desenfileirar, queue = ");
    print_util::print_queue(&queue);

    // Obter o tamanho da fila
    let size = queue.len();
    print!("\nTamanho da fila = {size}");

    // Verificar se a fila está vazia
    let is_empty = queue.is_empty();
    print!("\nA fila está vazia = {is_empty}");
}
