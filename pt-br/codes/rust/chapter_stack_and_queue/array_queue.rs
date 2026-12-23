/*
 * File: array_queue.rs
 * Created Time: 2023-02-06
 * Author: WSL0809 (wslzzy@outlook.com)
 */

/* Fila implementada com vetor circular */
struct ArrayQueue<T> {
    nums: Vec<T>,      // Vetor que armazena os elementos da fila
    front: i32,        // Índice do elemento do início da fila
    que_size: i32,     // Tamanho da fila
    que_capacity: i32, // Capacidade da fila
}

impl<T: Copy + Default> ArrayQueue<T> {
    /* Construtor */
    fn new(capacity: i32) -> ArrayQueue<T> {
        ArrayQueue {
            nums: vec![T::default(); capacity as usize],
            front: 0,
            que_size: 0,
            que_capacity: capacity,
        }
    }

    /* Obter a capacidade da fila */
    fn capacity(&self) -> i32 {
        self.que_capacity
    }

    /* Obter o tamanho da fila */
    fn size(&self) -> i32 {
        self.que_size
    }

    /* Verificar se a fila está vazia */
    fn is_empty(&self) -> bool {
        self.que_size == 0
    }

    /* Enfileirar um elemento */
    fn push(&mut self, num: T) {
        if self.que_size == self.capacity() {
            println!("A fila está cheia");
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        let rear = (self.front + self.que_size) % self.que_capacity;
        // Adicionar num ao fim da fila
        self.nums[rear as usize] = num;
        self.que_size += 1;
    }

    /* Desenfileirar do início */
    fn pop(&mut self) -> T {
        let num = self.peek();
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        self.front = (self.front + 1) % self.que_capacity;
        self.que_size -= 1;
        num
    }

    /* Consultar o elemento do início */
    fn peek(&self) -> T {
        if self.is_empty() {
            panic!("índice fora dos limites");
        }
        self.nums[self.front as usize]
    }

    /* Retornar um Vec com os elementos da fila */
    fn to_vector(&self) -> Vec<T> {
        let cap = self.que_capacity;
        let mut j = self.front;
        let mut arr = vec![T::default(); cap as usize];
        for i in 0..self.que_size {
            arr[i as usize] = self.nums[(j % cap) as usize];
            j += 1;
        }
        arr
    }
}

/* Código de teste */
fn main() {
    /* Inicializar a fila */
    let capacity = 10;
    let mut queue = ArrayQueue::new(capacity);

    /* Enfileirar elementos */
    queue.push(1);
    queue.push(3);
    queue.push(2);
    queue.push(5);
    queue.push(4);
    println!("queue = {:?}", queue.to_vector());

    /* Consultar o elemento do início */
    let peek = queue.peek();
    println!("Elemento do início (peek) = {}", peek);

    /* Desenfileirar um elemento */
    let pop = queue.pop();
    println!(
        "Elemento desenfileirado (pop) = {:?}, após desenfileirar, queue = {:?}",
        pop,
        queue.to_vector()
    );

    /* Obter o tamanho da fila */
    let size = queue.size();
    println!("Tamanho da fila = {}", size);

    /* Verificar se a fila está vazia */
    let is_empty = queue.is_empty();
    println!("A fila está vazia = {}", is_empty);

    /* Testar o vetor circular */
    for i in 0..10 {
        queue.push(i);
        queue.pop();
        println!("Após a rodada de enfileirar e desenfileirar nº {:?}, queue = {:?}", i, queue.to_vector());
    }
}
