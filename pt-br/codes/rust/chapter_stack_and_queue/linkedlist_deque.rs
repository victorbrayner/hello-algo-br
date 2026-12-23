/*
 * File: linkedlist_deque.rs
 * Created Time: 2023-03-11
 * Author: codingonion (coderonion@gmail.com)
 */

use hello_algo_rust::include::print_util;

use std::cell::RefCell;
use std::rc::Rc;

/* Nó da lista duplamente encadeada */
pub struct ListNode<T> {
    pub val: T,                                 // Valor do nó
    pub next: Option<Rc<RefCell<ListNode<T>>>>, // Ponteiro compartilhado para o próximo nó
    pub prev: Option<Rc<RefCell<ListNode<T>>>>, // Ponteiro compartilhado para o nó anterior
}

impl<T> ListNode<T> {
    pub fn new(val: T) -> Rc<RefCell<ListNode<T>>> {
        Rc::new(RefCell::new(ListNode {
            val,
            next: None,
            prev: None,
        }))
    }
}

/* Fila dupla implementada com lista duplamente encadeada */
#[allow(dead_code)]
pub struct LinkedListDeque<T> {
    front: Option<Rc<RefCell<ListNode<T>>>>, // Nó cabeça (front)
    rear: Option<Rc<RefCell<ListNode<T>>>>,  // Nó cauda (rear)
    que_size: usize,                         // Tamanho da fila dupla
}

impl<T: Copy> LinkedListDeque<T> {
    pub fn new() -> Self {
        Self {
            front: None,
            rear: None,
            que_size: 0,
        }
    }

    /* Obter o tamanho da fila dupla */
    pub fn size(&self) -> usize {
        return self.que_size;
    }

    /* Verificar se a fila dupla está vazia */
    pub fn is_empty(&self) -> bool {
        return self.que_size == 0;
    }

    /* Enfileirar em qualquer das extremidades */
    fn push(&mut self, num: T, is_front: bool) {
        let node = ListNode::new(num);
        // Enfileirar no início
        if is_front {
            match self.front.take() {
                // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
                None => {
                    self.rear = Some(node.clone());
                    self.front = Some(node);
                }
                // Adicionar node ao início da lista encadeada
                Some(old_front) => {
                    old_front.borrow_mut().prev = Some(node.clone());
                    node.borrow_mut().next = Some(old_front);
                    self.front = Some(node); // Atualizar o nó cabeça
                }
            }
        }
        // Enfileirar no fim
        else {
            match self.rear.take() {
                // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
                None => {
                    self.front = Some(node.clone());
                    self.rear = Some(node);
                }
                // Adicionar node ao final da lista encadeada
                Some(old_rear) => {
                    old_rear.borrow_mut().next = Some(node.clone());
                    node.borrow_mut().prev = Some(old_rear);
                    self.rear = Some(node); // Atualizar o nó cauda
                }
            }
        }
        self.que_size += 1; // Atualizar o tamanho da fila dupla
    }

    /* Enfileirar no início */
    pub fn push_first(&mut self, num: T) {
        self.push(num, true);
    }

    /* Enfileirar no fim */
    pub fn push_last(&mut self, num: T) {
        self.push(num, false);
    }

    /* Desenfileirar de qualquer das extremidades */
    fn pop(&mut self, is_front: bool) -> Option<T> {
        // Se a fila dupla estiver vazia, retornar None imediatamente
        if self.is_empty() {
            return None;
        };
        // Desenfileirar do início
        if is_front {
            self.front.take().map(|old_front| {
                match old_front.borrow_mut().next.take() {
                    Some(new_front) => {
                        new_front.borrow_mut().prev.take();
                        self.front = Some(new_front); // Atualizar o nó cabeça
                    }
                    None => {
                        self.rear.take();
                    }
                }
                self.que_size -= 1; // Atualizar o tamanho da fila dupla
                old_front.borrow().val
            })
        }
        // Desenfileirar do fim
        else {
            self.rear.take().map(|old_rear| {
                match old_rear.borrow_mut().prev.take() {
                    Some(new_rear) => {
                        new_rear.borrow_mut().next.take();
                        self.rear = Some(new_rear); // Atualizar o nó cauda
                    }
                    None => {
                        self.front.take();
                    }
                }
                self.que_size -= 1; // Atualizar o tamanho da fila dupla
                old_rear.borrow().val
            })
        }
    }

    /* Desenfileirar do início */
    pub fn pop_first(&mut self) -> Option<T> {
        return self.pop(true);
    }

    /* Desenfileirar do fim */
    pub fn pop_last(&mut self) -> Option<T> {
        return self.pop(false);
    }

    /* Obter uma referência ao nó do início da fila */
    pub fn peek_first(&self) -> Option<&Rc<RefCell<ListNode<T>>>> {
        self.front.as_ref()
    }

    /* Obter uma referência ao nó do fim da fila */
    pub fn peek_last(&self) -> Option<&Rc<RefCell<ListNode<T>>>> {
        self.rear.as_ref()
    }

    /* Retornar um vetor para impressão */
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
    /* Inicializar a fila dupla */
    let mut deque = LinkedListDeque::new();
    deque.push_last(3);
    deque.push_last(2);
    deque.push_last(5);
    print!("deque = ");
    print_util::print_array(&deque.to_array(deque.peek_first()));

    /* Consultar os elementos do início e do fim */
    let peek_first = deque.peek_first().unwrap().borrow().val;
    print!("\nElemento do início (peek_first) = {}", peek_first);
    let peek_last = deque.peek_last().unwrap().borrow().val;
    print!("\nElemento do fim (peek_last) = {}", peek_last);

    /* Enfileirar elementos */
    deque.push_last(4);
    print!("\nApós enfileirar 4 no fim, deque = ");
    print_util::print_array(&deque.to_array(deque.peek_first()));
    deque.push_first(1);
    print!("\nApós enfileirar 1 no início, deque = ");
    print_util::print_array(&deque.to_array(deque.peek_first()));

    /* Desenfileirar elementos das duas extremidades */
    let pop_last = deque.pop_last().unwrap();
    print!("\nDesenfileirado do fim = {}, após a remoção, deque = ", pop_last);
    print_util::print_array(&deque.to_array(deque.peek_first()));
    let pop_first = deque.pop_first().unwrap();
    print!("\nDesenfileirado do início = {}, após a remoção, deque = ", pop_first);
    print_util::print_array(&deque.to_array(deque.peek_first()));

    /* Obter o tamanho da fila dupla */
    let size = deque.size();
    print!("\nTamanho da fila dupla = {}", size);

    /* Verificar se a fila dupla está vazia */
    let is_empty = deque.is_empty();
    print!("\nA fila dupla está vazia = {}", is_empty);
}
