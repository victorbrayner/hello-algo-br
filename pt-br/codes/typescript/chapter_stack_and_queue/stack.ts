/**
 * File: stack.ts
 * Created Time: 2022-12-04
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

/* Código de teste */
/* Inicializar a pilha */
// TypeScript não tem classe de pilha nativa; usar Array como pilha
const stack: number[] = [];

/* Empilhar elementos */
stack.push(1);
stack.push(3);
stack.push(2);
stack.push(5);
stack.push(4);
console.log('stack =', stack);

/* Consultar o elemento do topo */
const peek = stack[stack.length - 1];
console.log('Elemento do topo (peek) =', peek);

/* Desempilhar um elemento */
const pop = stack.pop();
console.log('Elemento desempilhado (pop) =', pop);
console.log('Após desempilhar, stack =', stack);

/* Obter o tamanho da pilha */
const size = stack.length;
console.log('Tamanho da pilha =', size);

/* Verificar se a pilha está vazia */
const isEmpty = stack.length === 0;
console.log('A pilha está vazia =', isEmpty);

export {};
