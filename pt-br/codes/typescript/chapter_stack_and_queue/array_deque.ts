/**
 * File: array_deque.ts
 * Created Time: 2023-02-28
 * Author: Zhuo Qinyue (1403450829@qq.com)
 */

/* Fila dupla implementada com vetor circular */
class ArrayDeque {
    private nums: number[]; // Vetor que armazena os elementos da fila dupla
    private front: number; // Índice do elemento do início da fila
    private queSize: number; // Tamanho da fila dupla

    /* Construtor */
    constructor(capacity: number) {
        this.nums = new Array(capacity);
        this.front = 0;
        this.queSize = 0;
    }

    /* Obter a capacidade da fila dupla */
    capacity(): number {
        return this.nums.length;
    }

    /* Obter o tamanho da fila dupla */
    size(): number {
        return this.queSize;
    }

    /* Verificar se a fila dupla está vazia */
    isEmpty(): boolean {
        return this.queSize === 0;
    }

    /* Calcular o índice no vetor circular */
    index(i: number): number {
        // Com o resto da divisão, ligar o final do vetor ao começo
        // Quando i passa do final do vetor, volta ao começo
        // Quando i passa do começo do vetor, volta ao final
        return (i + this.capacity()) % this.capacity();
    }

    /* Enfileirar no início */
    pushFirst(num: number): void {
        if (this.queSize === this.capacity()) {
            console.log('A fila dupla está cheia');
            return;
        }
        // Mover o índice do início da fila uma posição para a esquerda
        // Com o resto da divisão, front volta ao final do vetor se passar do começo
        this.front = this.index(this.front - 1);
        // Adicionar num ao início da fila
        this.nums[this.front] = num;
        this.queSize++;
    }

    /* Enfileirar no fim */
    pushLast(num: number): void {
        if (this.queSize === this.capacity()) {
            console.log('A fila dupla está cheia');
            return;
        }
        // Calcular o índice da posição logo após o último elemento da fila
        const rear: number = this.index(this.front + this.queSize);
        // Adicionar num ao fim da fila
        this.nums[rear] = num;
        this.queSize++;
    }

    /* Desenfileirar do início */
    popFirst(): number {
        const num: number = this.peekFirst();
        // Avançar o índice do início da fila em uma posição
        this.front = this.index(this.front + 1);
        this.queSize--;
        return num;
    }

    /* Desenfileirar do fim */
    popLast(): number {
        const num: number = this.peekLast();
        this.queSize--;
        return num;
    }

    /* Consultar o elemento do início */
    peekFirst(): number {
        if (this.isEmpty()) throw new Error('A fila dupla está vazia.');
        return this.nums[this.front];
    }

    /* Consultar o elemento do fim */
    peekLast(): number {
        if (this.isEmpty()) throw new Error('A fila dupla está vazia.');
        // Calcular o índice do último elemento da fila
        const last = this.index(this.front + this.queSize - 1);
        return this.nums[last];
    }

    /* Retornar um vetor para impressão */
    toArray(): number[] {
        // Copiar apenas os elementos que estão na fila dupla
        const res: number[] = [];
        for (let i = 0, j = this.front; i < this.queSize; i++, j++) {
            res[i] = this.nums[this.index(j)];
        }
        return res;
    }
}

/* Código de teste */
/* Inicializar a fila dupla */
const capacity = 5;
const deque: ArrayDeque = new ArrayDeque(capacity);
deque.pushLast(3);
deque.pushLast(2);
deque.pushLast(5);
console.log('deque = [' + deque.toArray() + ']');

/* Consultar os elementos do início e do fim */
const peekFirst = deque.peekFirst();
console.log('Elemento do início (peekFirst) = ' + peekFirst);
const peekLast = deque.peekLast();
console.log('Elemento do fim (peekLast) = ' + peekLast);

/* Enfileirar elementos */
deque.pushLast(4);
console.log('Após enfileirar 4 no fim, deque = [' + deque.toArray() + ']');
deque.pushFirst(1);
console.log('Após enfileirar 1 no início, deque = [' + deque.toArray() + ']');

/* Desenfileirar elementos das duas extremidades */
const popLast = deque.popLast();
console.log(
    'Desenfileirado do fim = ' +
        popLast +
        ', após a remoção, deque = [' +
        deque.toArray() +
        ']'
);
const popFirst = deque.popFirst();
console.log(
    'Desenfileirado do início = ' +
        popFirst +
        ', após a remoção, deque = [' +
        deque.toArray() +
        ']'
);

/* Obter o tamanho da fila dupla */
const size = deque.size();
console.log('Tamanho da fila dupla = ' + size);

/* Verificar se a fila dupla está vazia */
const isEmpty = deque.isEmpty();
console.log('A fila dupla está vazia = ' + isEmpty);

export {};
