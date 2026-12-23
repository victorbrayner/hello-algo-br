/**
 * File: linkedlist_deque.ts
 * Created Time: 2023-02-04
 * Author: Zhuo Qinyue (1403450829@qq.com)
 */

/* Nó da lista duplamente encadeada */
class ListNode {
    prev: ListNode | null; // Referência ao nó anterior
    next: ListNode | null; // Referência ao próximo nó
    val: number; // Valor do nó

    constructor(val: number) {
        this.val = val;
        this.next = null;
        this.prev = null;
    }
}

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
    private front: ListNode; // Nó cabeça (front)
    private rear: ListNode; // Nó cauda (rear)
    private queSize: number; // Tamanho da fila dupla

    constructor() {
        this.front = null;
        this.rear = null;
        this.queSize = 0;
    }

    /* Enfileirar no fim */
    pushLast(val: number): void {
        const node: ListNode = new ListNode(val);
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (this.queSize === 0) {
            this.front = node;
            this.rear = node;
        } else {
            // Adicionar node ao final da lista encadeada
            this.rear.next = node;
            node.prev = this.rear;
            this.rear = node; // Atualizar o nó cauda
        }
        this.queSize++;
    }

    /* Enfileirar no início */
    pushFirst(val: number): void {
        const node: ListNode = new ListNode(val);
        // Se a lista encadeada estiver vazia, fazer front e rear apontarem para node
        if (this.queSize === 0) {
            this.front = node;
            this.rear = node;
        } else {
            // Adicionar node ao início da lista encadeada
            this.front.prev = node;
            node.next = this.front;
            this.front = node; // Atualizar o nó cabeça
        }
        this.queSize++;
    }

    /* Desenfileirar do fim */
    popLast(): number {
        if (this.queSize === 0) {
            return null;
        }
        const value: number = this.rear!.val; // Guardar o valor do nó cauda
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (this.queSize === 1) {
            this.front = null;
            this.rear = null;
        }
        // Remover o nó cauda
        else {
            let temp: ListNode = this.rear!.prev;
            temp!.next = null;
            this.rear!.prev = null;
            this.rear = temp; // Atualizar o nó cauda
        }
        this.queSize--;
        return value;
    }

    /* Desenfileirar do início */
    popFirst(): number {
        if (this.queSize === 0) {
            return null;
        }
        const value: number = this.front.val; // Guardar o valor do nó cabeça
        // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
        if (this.queSize === 1) {
            this.front = null;
            this.rear = null;
        }
        // Remover o nó cabeça
        else {
            let temp: ListNode = this.front!.next;
            temp!.prev = null;
            this.front!.next = null;
            this.front = temp; // Atualizar o nó cabeça
        }
        this.queSize--;
        return value;
    }

    /* Consultar o elemento do fim */
    peekLast(): number {
        return this.queSize === 0 ? null : this.rear.val;
    }

    /* Consultar o elemento do início */
    peekFirst(): number {
        return this.queSize === 0 ? null : this.front.val;
    }

    /* Obter o tamanho da fila dupla */
    size(): number {
        return this.queSize;
    }

    /* Verificar se a fila dupla está vazia */
    isEmpty(): boolean {
        return this.queSize === 0;
    }

    /* Imprimir a fila dupla */
    print(): void {
        const arr: number[] = [];
        let temp: ListNode = this.front;
        while (temp !== null) {
            arr.push(temp.val);
            temp = temp.next;
        }
        console.log('[' + arr.join(', ') + ']');
    }
}

/* Código de teste */
/* Inicializar a fila dupla */
const linkedListDeque: LinkedListDeque = new LinkedListDeque();
linkedListDeque.pushLast(3);
linkedListDeque.pushLast(2);
linkedListDeque.pushLast(5);
console.log('linkedListDeque = ');
linkedListDeque.print();

/* Consultar os elementos do início e do fim */
const peekFirst: number = linkedListDeque.peekFirst();
console.log('Elemento do início (peekFirst) = ' + peekFirst);
const peekLast: number = linkedListDeque.peekLast();
console.log('Elemento do fim (peekLast) = ' + peekLast);

/* Enfileirar elementos */
linkedListDeque.pushLast(4);
console.log('Após enfileirar 4 no fim, linkedListDeque = ');
linkedListDeque.print();
linkedListDeque.pushFirst(1);
console.log('Após enfileirar 1 no início, linkedListDeque = ');
linkedListDeque.print();

/* Desenfileirar elementos das duas extremidades */
const popLast: number = linkedListDeque.popLast();
console.log('Desenfileirado do fim = ' + popLast + ', após a remoção, linkedListDeque = ');
linkedListDeque.print();
const popFirst: number = linkedListDeque.popFirst();
console.log('Desenfileirado do início = ' + popFirst + ', após a remoção, linkedListDeque = ');
linkedListDeque.print();

/* Obter o tamanho da fila dupla */
const size: number = linkedListDeque.size();
console.log('Tamanho da fila dupla = ' + size);

/* Verificar se a fila dupla está vazia */
const isEmpty: boolean = linkedListDeque.isEmpty();
console.log('A fila dupla está vazia = ' + isEmpty);
