/**
 * File: linkedlist_queue.ts
 * Created Time: 2022-12-19
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

import { ListNode } from '../modules/ListNode';

/* Fila implementada com lista encadeada */
class LinkedListQueue {
    private front: ListNode | null; // Nó cabeça (front)
    private rear: ListNode | null; // Nó cauda (rear)
    private queSize: number = 0;

    constructor() {
        this.front = null;
        this.rear = null;
    }

    /* Obter o tamanho da fila */
    get size(): number {
        return this.queSize;
    }

    /* Verificar se a fila está vazia */
    isEmpty(): boolean {
        return this.size === 0;
    }

    /* Enfileirar um elemento */
    push(num: number): void {
        // Adicionar um nó com num depois do nó cauda
        const node = new ListNode(num);
        // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
        if (!this.front) {
            this.front = node;
            this.rear = node;
            // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
        } else {
            this.rear!.next = node;
            this.rear = node;
        }
        this.queSize++;
    }

    /* Desenfileirar do início */
    pop(): number {
        const num = this.peek();
        if (!this.front) throw new Error('A fila está vazia');
        // Remover o nó cabeça
        this.front = this.front.next;
        this.queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    peek(): number {
        if (this.size === 0) throw new Error('A fila está vazia');
        return this.front!.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    toArray(): number[] {
        let node = this.front;
        const res = new Array<number>(this.size);
        for (let i = 0; i < res.length; i++) {
            res[i] = node!.val;
            node = node!.next;
        }
        return res;
    }
}

/* Código de teste */
/* Inicializar a fila */
const queue = new LinkedListQueue();

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);
console.log('queue = ' + queue.toArray());

/* Consultar o elemento do início */
const peek = queue.peek();
console.log('Elemento do início (peek) = ' + peek);

/* Desenfileirar um elemento */
const pop = queue.pop();
console.log('Elemento desenfileirado (pop) = ' + pop + ', após desenfileirar, queue = ' + queue.toArray());

/* Obter o tamanho da fila */
const size = queue.size;
console.log('Tamanho da fila = ' + size);

/* Verificar se a fila está vazia */
const isEmpty = queue.isEmpty();
console.log('A fila está vazia = ' + isEmpty);

export {};
