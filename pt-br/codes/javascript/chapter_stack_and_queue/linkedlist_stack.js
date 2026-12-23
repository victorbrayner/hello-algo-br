/**
 * File: linkedlist_stack.js
 * Created Time: 2022-12-22
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

const { ListNode } = require('../modules/ListNode');

/* Pilha implementada com lista encadeada */
class LinkedListStack {
    #stackPeek; // Usar o nó cabeça como topo da pilha
    #stkSize = 0; // Tamanho da pilha

    constructor() {
        this.#stackPeek = null;
    }

    /* Obter o tamanho da pilha */
    get size() {
        return this.#stkSize;
    }

    /* Verificar se a pilha está vazia */
    isEmpty() {
        return this.size === 0;
    }

    /* Empilhar um elemento */
    push(num) {
        const node = new ListNode(num);
        node.next = this.#stackPeek;
        this.#stackPeek = node;
        this.#stkSize++;
    }

    /* Desempilhar o elemento do topo */
    pop() {
        const num = this.peek();
        this.#stackPeek = this.#stackPeek.next;
        this.#stkSize--;
        return num;
    }

    /* Consultar o elemento do topo */
    peek() {
        if (!this.#stackPeek) throw new Error('A pilha está vazia');
        return this.#stackPeek.val;
    }

    /* Retornar os elementos da lista encadeada em um vetor */
    toArray() {
        let node = this.#stackPeek;
        const res = new Array(this.size);
        for (let i = res.length - 1; i >= 0; i--) {
            res[i] = node.val;
            node = node.next;
        }
        return res;
    }
}

/* Código de teste */
/* Inicializar a pilha */
const stack = new LinkedListStack();

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);
console.log('stack = ' + stack.toArray());

/* Consultar o elemento do topo */
const peek = stack.peek();
console.log('Elemento do topo (peek) = ' + peek);

/* Desempilhar um elemento */
const pop = stack.pop();
console.log('Elemento desempilhado (pop) = ' + pop + ', após desempilhar, stack = ' + stack.toArray());

/* Obter o tamanho da pilha */
const size = stack.size;
console.log('Tamanho da pilha = ' + size);

/* Verificar se a pilha está vazia */
const isEmpty = stack.isEmpty();
console.log('A pilha está vazia = ' + isEmpty);
