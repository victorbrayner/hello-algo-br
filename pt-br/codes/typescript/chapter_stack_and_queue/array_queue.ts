/**
 * File: array_queue.ts
 * Created Time: 2022-12-11
 * Author: S-N-O-R-L-A-X (snorlax.xu@outlook.com)
 */

/* Fila implementada com vetor circular */
class ArrayQueue {
    private nums: number[]; // Vetor que armazena os elementos da fila
    private front: number; // Índice do elemento do início da fila
    private queSize: number; // Tamanho da fila

    constructor(capacity: number) {
        this.nums = new Array(capacity);
        this.front = this.queSize = 0;
    }

    /* Obter a capacidade da fila */
    get capacity(): number {
        return this.nums.length;
    }

    /* Obter o tamanho da fila */
    get size(): number {
        return this.queSize;
    }

    /* Verificar se a fila está vazia */
    isEmpty(): boolean {
        return this.queSize === 0;
    }

    /* Enfileirar um elemento */
    push(num: number): void {
        if (this.size === this.capacity) {
            console.log('A fila está cheia');
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        // Com o resto da divisão, rear volta ao começo do vetor se passar do final
        const rear = (this.front + this.queSize) % this.capacity;
        // Adicionar num ao fim da fila
        this.nums[rear] = num;
        this.queSize++;
    }

    /* Desenfileirar do início */
    pop(): number {
        const num = this.peek();
        // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
        this.front = (this.front + 1) % this.capacity;
        this.queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    peek(): number {
        if (this.isEmpty()) throw new Error('A fila está vazia');
        return this.nums[this.front];
    }

    /* Retornar os elementos em um vetor */
    toArray(): number[] {
        // Copiar apenas os elementos que estão na fila
        const arr = new Array(this.size);
        for (let i = 0, j = this.front; i < this.size; i++, j++) {
            arr[i] = this.nums[j % this.capacity];
        }
        return arr;
    }
}

/* Código de teste */
/* Inicializar a fila */
const capacity = 10;
const queue = new ArrayQueue(capacity);

/* Enfileirar elementos */
queue.push(1);
queue.push(3);
queue.push(2);
queue.push(5);
queue.push(4);
console.log('queue =', queue.toArray());

/* Consultar o elemento do início */
const peek = queue.peek();
console.log('Elemento do início (peek) = ' + peek);

/* Desenfileirar um elemento */
const pop = queue.pop();
console.log('Elemento desenfileirado (pop) = ' + pop + ', após desenfileirar, queue =', queue.toArray());

/* Obter o tamanho da fila */
const size = queue.size;
console.log('Tamanho da fila = ' + size);

/* Verificar se a fila está vazia */
const isEmpty = queue.isEmpty();
console.log('A fila está vazia = ' + isEmpty);

/* Testar o vetor circular */
for (let i = 0; i < 10; i++) {
    queue.push(i);
    queue.pop();
    console.log('Após a rodada ' + i + ' de enfileirar e desenfileirar, queue =', queue.toArray());
}

export {};
