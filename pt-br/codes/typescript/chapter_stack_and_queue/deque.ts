/**
 * File: deque.ts
 * Created Time: 2023-01-17
 * Author: Zhuo Qinyue (1403450829@qq.com)
 */

/* Código de teste */
/* Inicializar a fila dupla */
// TypeScript não tem fila dupla nativa; usar Array como fila dupla
const deque: number[] = [];

/* Enfileirar elementos */
deque.push(2);
deque.push(5);
deque.push(4);
// Como a fila dupla usa um vetor, unshift() tem complexidade de tempo O(n)
deque.unshift(3);
deque.unshift(1);
console.log('deque = ', deque);

/* Consultar os elementos do início e do fim */
const peekFirst: number = deque[0];
console.log('Elemento do início (peekFirst) = ' + peekFirst);
const peekLast: number = deque[deque.length - 1];
console.log('Elemento do fim (peekLast) = ' + peekLast);

/* Desenfileirar elementos das duas extremidades */
// Como a fila dupla usa um vetor, shift() tem complexidade de tempo O(n)
const popFront: number = deque.shift() as number;
console.log(
    'Desenfileirado do início (popFront) = ' + popFront + ', após a remoção, deque = ' + deque
);
const popBack: number = deque.pop() as number;
console.log(
    'Desenfileirado do fim (popBack) = ' + popBack + ', após a remoção, deque = ' + deque
);

/* Obter o tamanho da fila dupla */
const size: number = deque.length;
console.log('Tamanho da fila dupla = ' + size);

/* Verificar se a fila dupla está vazia */
const isEmpty: boolean = size === 0;
console.log('A fila dupla está vazia = ' + isEmpty);

export {};
