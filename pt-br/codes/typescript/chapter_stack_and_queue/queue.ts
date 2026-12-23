/**
 * File: queue.ts
 * Created Time: 2022-12-05
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

/* Código de teste */
/* Inicializar a fila */
// TypeScript não tem fila nativa; usar Array como fila
const queue: number[] = [];

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);
console.log('queue =', queue);

/* Consultar o elemento do início */
const peek = queue[0];
console.log('Elemento do início (peek) =', peek);

/* Desenfileirar um elemento */
// Como a fila usa um vetor, shift() tem complexidade de tempo O(n)
const pop = queue.shift();
console.log('Elemento desenfileirado (pop) =', pop, '| após desenfileirar, queue = ', queue);

/* Obter o tamanho da fila */
const size = queue.length;
console.log('Tamanho da fila =', size);

/* Verificar se a fila está vazia */
const isEmpty = queue.length === 0;
console.log('A fila está vazia = ', isEmpty);

export {};
