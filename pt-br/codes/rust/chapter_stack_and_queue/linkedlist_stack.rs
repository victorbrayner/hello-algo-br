/*
 * File: linkedlist_stack.rs
 * Created Time: 2023-03-11
 * Author: codingonion (coderonion@gmail.com)
 */

use hello_algo_rust::include::{print_util, ListNode};

use std::cell::RefCell;
use std::rc::Rc;

/* Pilha implementada com lista encadeada */
#[allow(dead_code)]
pub struct LinkedListStack<T> {
    stack_peek: Option<Rc<RefCell<ListNode<T>>>>, // Usar o nó cabeça como topo da pilha
    stk_size: usize,                              // Tamanho da pilha
}

impl<T: Copy> LinkedListStack<T> {
    pub fn new() -> Self {
        Self {
            stack_peek: None,
            stk_size: 0,
        }
    }

    /* Obter o tamanho da pilha */
    pub fn size(&self) -> usize {
        return self.stk_size;
    }

    /* Verificar se a pilha está vazia */
    pub fn is_empty(&self) -> bool {
        return self.size() == 0;
    }

    /* Empilhar um elemento */
    pub fn push(&mut self, num: T) {
        let node = ListNode::new(num);
        node.borrow_mut().next = self.stack_peek.take();
        self.stack_peek = Some(node);
        self.stk_size += 1;
    }

    /* Desempilhar o elemento do topo */
    pub fn pop(&mut self) -> Option<T> {
        self.stack_peek.take().map(|old_head| {
            self.stack_peek = old_head.borrow_mut().next.take();
            self.stk_size -= 1;

            old_head.borrow().val
        })
    }

    /* Obter uma referência ao nó do topo da pilha */
    pub fn peek(&self) -> Option<&Rc<RefCell<ListNode<T>>>> {
        self.stack_peek.as_ref()
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    pub fn to_array(&self) -> Vec<T> {
        fn _to_array<T: Sized + Copy>(head: Option<&Rc<RefCell<ListNode<T>>>>) -> Vec<T> {
            if let Some(node) = head {
                let mut nums = _to_array(node.borrow().next.as_ref());
                nums.push(node.borrow().val);
                return nums;
            }
            return Vec::new();
        }

        _to_array(self.peek())
    }
}

/* Código de teste */
fn main() {
    /* Inicializar a pilha */
    let mut stack = LinkedListStack::new();

    /* Empilhar elementos */
    stack.push(1);
    stack.push(3);
    stack.push(2);
    stack.push(5);
    stack.push(4);
    print!("stack = ");
    print_util::print_array(&stack.to_array());

    /* Consultar o elemento do topo */
    let peek = stack.peek().unwrap().borrow().val;
    print!("\nElemento do topo (peek) = {}", peek);

    /* Desempilhar um elemento */
    let pop = stack.pop().unwrap();
    print!("\nElemento desempilhado (pop) = {}, após desempilhar, stack = ", pop);
    print_util::print_array(&stack.to_array());

    /* Obter o tamanho da pilha */
    let size = stack.size();
    print!("\nTamanho da pilha = {}", size);

    /* Verificar se a pilha está vazia */
    let is_empty = stack.is_empty();
    print!("\nA pilha está vazia = {}", is_empty);
}
