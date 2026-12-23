/*
 * File: array_deque.rs
 * Created Time: 2023-03-11
 * Author: codingonion (coderonion@gmail.com)
 */
use hello_algo_rust::include::print_util;
/* Fila dupla implementada com vetor circular */
struct ArrayDeque<T> {
    nums: Vec<T>,    // Vetor que armazena os elementos da fila dupla
    front: usize,    // Índice do elemento do início da fila
    que_size: usize, // Tamanho da fila dupla
}

impl<T: Copy + Default> ArrayDeque<T> {
    /* Construtor */
    pub fn new(capacity: usize) -> Self {
        Self {
            nums: vec![T::default(); capacity],
            front: 0,
            que_size: 0,
        }
    }

    /* Obter a capacidade da fila dupla */
    pub fn capacity(&self) -> usize {
        self.nums.len()
    }

    /* Obter o tamanho da fila dupla */
    pub fn size(&self) -> usize {
        self.que_size
    }

    /* Verificar se a fila dupla está vazia */
    pub fn is_empty(&self) -> bool {
        self.que_size == 0
    }

    /* Calcular o índice no vetor circular */
    fn index(&self, i: i32) -> usize {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        ((i + self.capacity() as i32) % self.capacity() as i32) as usize
    }

    /* Enfileirar no início */
    pub fn push_first(&mut self, num: T) {
        if self.que_size == self.capacity() {
            println!("A fila dupla está cheia");
            return;
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        self.front = self.index(self.front as i32 - 1);
        // Adicionar num ao início da fila
        self.nums[self.front] = num;
        self.que_size += 1;
    }

    /* Enfileirar no fim */
    pub fn push_last(&mut self, num: T) {
        if self.que_size == self.capacity() {
            println!("A fila dupla está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        let rear = self.index(self.front as i32 + self.que_size as i32);
        // Adicionar num ao fim da fila
        self.nums[rear] = num;
        self.que_size += 1;
    }

    /* Desenfileirar do início */
    fn pop_first(&mut self) -> T {
        let num = self.peek_first();
        // Avançar o índice do início da fila em uma posição
        self.front = self.index(self.front as i32 + 1);
        self.que_size -= 1;
        num
    }

    /* Desenfileirar do fim */
    fn pop_last(&mut self) -> T {
        let num = self.peek_last();
        self.que_size -= 1;
        num
    }

    /* Consultar o elemento do início */
    fn peek_first(&self) -> T {
        if self.is_empty() {
            panic!("A fila dupla está vazia")
        };
        self.nums[self.front]
    }

    /* Consultar o elemento do fim */
    fn peek_last(&self) -> T {
        if self.is_empty() {
            panic!("A fila dupla está vazia")
        };
        // Calcular o índice do último elemento da fila
        let last = self.index(self.front as i32 + self.que_size as i32 - 1);
        self.nums[last]
    }

    /* Retornar um vetor para impressão */
    fn to_array(&self) -> Vec<T> {
        // Copiar apenas os elementos que estão na fila dupla
        let mut res = vec![T::default(); self.que_size];
        let mut j = self.front;
        for i in 0..self.que_size {
            res[i] = self.nums[self.index(j as i32)];
            j += 1;
        }
        res
    }
}

/* Código de teste */
fn main() {
    /* Inicializar a fila dupla */
    let mut deque = ArrayDeque::new(10);
    deque.push_last(3);
    deque.push_last(2);
    deque.push_last(5);
    print!("deque = ");
    print_util::print_array(&deque.to_array());

    /* Consultar os elementos do início e do fim */
    let peek_first = deque.peek_first();
    print!("\nElemento do início (peek_first) = {}", peek_first);
    let peek_last = deque.peek_last();
    print!("\nElemento do fim (peek_last) = {}", peek_last);

    /* Enfileirar elementos */
    deque.push_last(4);
    print!("\nApós enfileirar 4 no fim, deque = ");
    print_util::print_array(&deque.to_array());
    deque.push_first(1);
    print!("\nApós enfileirar 1 no início, deque = ");
    print_util::print_array(&deque.to_array());

    /* Desenfileirar elementos das duas extremidades */
    let pop_last = deque.pop_last();
    print!("\nDesenfileirado do fim = {}, após a remoção, deque = ", pop_last);
    print_util::print_array(&deque.to_array());
    let pop_first = deque.pop_first();
    print!("\nDesenfileirado do início = {}, após a remoção, deque = ", pop_first);
    print_util::print_array(&deque.to_array());

    /* Obter o tamanho da fila dupla */
    let size = deque.size();
    print!("\nTamanho da fila dupla = {}", size);

    /* Verificar se a fila dupla está vazia */
    let is_empty = deque.is_empty();
    print!("\nA fila dupla está vazia = {}", is_empty);
}
