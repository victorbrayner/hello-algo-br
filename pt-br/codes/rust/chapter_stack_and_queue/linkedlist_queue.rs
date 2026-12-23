/*
 * File: linkedlist_queue.rs
 * Created Time: 2023-03-11
 * Author: codingonion (coderonion@gmail.com)
 */

use hello_algo_rust::include::{print_util, ListNode};

use std::cell::RefCell;
use std::rc::Rc;

/* Fila implementada com lista encadeada */
#[allow(dead_code)]
pub struct LinkedListQueue<T> {
    front: Option<Rc<RefCell<ListNode<T>>>>, // Nó cabeça (front)
    rear: Option<Rc<RefCell<ListNode<T>>>>,  // Nó cauda (rear)
    que_size: usize,                         // Tamanho da fila
}

impl<T: Copy> LinkedListQueue<T> {
    pub fn new() -> Self {
        Self {
            front: None,
            rear: None,
            que_size: 0,
        }
    }

    /* Obter o tamanho da fila */
    pub fn size(&self) -> usize {
        return self.que_size;
    }

    /* Verificar se a fila está vazia */
    pub fn is_empty(&self) -> bool {
        return self.que_size == 0;
    }

    /* Enfileirar um elemento */
    pub fn push(&mut self, num: T) {
        // Adicionar um nó com num depois do nó cauda
        let new_rear = ListNode::new(num);
        match self.rear.take() {
            // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
            Some(old_rear) => {
                old_rear.borrow_mut().next = Some(new_rear.clone());
                self.rear = Some(new_rear);
            }
            // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
            None => {
                self.front = Some(new_rear.clone());
                self.rear = Some(new_rear);
            }
        }
        self.que_size += 1;
    }

    /* Desenfileirar do início */
    pub fn pop(&mut self) -> Option<T> {
        self.front.take().map(|old_front| {
            match old_front.borrow_mut().next.take() {
                Some(new_front) => {
                    self.front = Some(new_front);
                }
                None => {
                    self.rear.take();
                }
            }
            self.que_size -= 1;
            old_front.borrow().val
        })
    }

    /* Obter uma referência ao nó do início da fila */
    pub fn peek(&self) -> Option<&Rc<RefCell<ListNode<T>>>> {
        self.front.as_ref()
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    pub fn to_array(&self, head: Option<&Rc<RefCell<ListNode<T>>>>) -> Vec<T> {
        let mut res: Vec<T> = Vec::new();

        fn recur<T: Copy>(cur: Option<&Rc<RefCell<ListNode<T>>>>, res: &mut Vec<T>) {
            if let Some(cur) = cur {
                res.push(cur.borrow().val);
                recur(cur.borrow().next.as_ref(), res);
            }
        }

        recur(head, &mut res);

        res
    }
}

/* Código de teste */
fn main() {
    /* Inicializar a fila */
    let mut queue = LinkedListQueue::new();

    /* Enfileirar elementos */
    queue.push(1);
    queue.push(3);
    queue.push(2);
    queue.push(5);
    queue.push(4);
    print!("queue = ");
    print_util::print_array(&queue.to_array(queue.peek()));

    /* Consultar o elemento do início */
    let peek = queue.peek().unwrap().borrow().val;
    print!("\nElemento do início (peek) = {}", peek);

    /* Desenfileirar um elemento */
    let pop = queue.pop().unwrap();
    print!("\nElemento desenfileirado (pop) = {}, após desenfileirar, queue = ", pop);
    print_util::print_array(&queue.to_array(queue.peek()));

    /* Obter o tamanho da fila */
    let size = queue.size();
    print!("\nTamanho da fila = {}", size);

    /* Verificar se a fila está vazia */
    let is_empty = queue.is_empty();
    print!("\nA fila está vazia = {}", is_empty);
}
