/**
 * File: array_stack.js
 * Created Time: 2022-12-09
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

/* Pilha implementada com vetor */
class ArrayStack {
    #stack;
    constructor() {
        this.#stack = [];
    }

    /* Obter o tamanho da pilha */
    get size() {
        return this.#stack.length;
    }

    /* Verificar se a pilha está vazia */
    isEmpty() {
        return this.#stack.length === 0;
    }

    /* Empilhar um elemento */
    push(num) {
        this.#stack.push(num);
    }

    /* Desempilhar o elemento do topo */
    pop() {
        if (this.isEmpty()) throw new Error('A pilha está vazia');
        return this.#stack.pop();
    }

    /* Consultar o elemento do topo */
    top() {
        if (this.isEmpty()) throw new Error('A pilha está vazia');
        return this.#stack[this.#stack.length - 1];
    }

    /* Retornar o vetor interno */
    toArray() {
        return this.#stack;
    }
}

/* Código de teste */
/* Inicializar a pilha */
const stack = new ArrayStack();

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);
console.log('stack = ');
console.log(stack.toArray());

/* Consultar o elemento do topo */
const top = stack.top();
console.log('Elemento do topo (top) = ' + top);

/* Desempilhar um elemento */
const pop = stack.pop();
console.log('Elemento desempilhado (pop) = ' + pop + ', após desempilhar, stack = ');
console.log(stack.toArray());

/* Obter o tamanho da pilha */
const size = stack.size;
console.log('Tamanho da pilha = ' + size);

/* Verificar se a pilha está vazia */
const isEmpty = stack.isEmpty();
console.log('A pilha está vazia = ' + isEmpty);
