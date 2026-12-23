/**
 * File: array_deque.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

/* Fila dupla implementada com vetor circular */
class ArrayDeque {
  late List<int> _nums; // Vetor que armazena os elementos da fila dupla
  late int _front; // Índice do elemento do início da fila
  late int _queSize; // Tamanho da fila dupla

  /* Construtor */
  ArrayDeque(int capacity) {
    this._nums = List.filled(capacity, 0);
    this._front = this._queSize = 0;
  }

  /* Obter a capacidade da fila dupla */
  int capacity() {
    return _nums.length;
  }

  /* Obter o tamanho da fila dupla */
  int size() {
    return _queSize;
  }

  /* Verificar se a fila dupla está vazia */
  bool isEmpty() {
    return _queSize == 0;
  }

  /* Calcular o índice no vetor circular */
  int index(int i) {
    // Com o resto da divisão, ligar o final do vetor ao começo
    // Quando i passa do final do vetor, volta ao começo
    // Quando i passa do começo do vetor, volta ao final
    return (i + capacity()) % capacity();
  }

  /* Enfileirar no início */
  void pushFirst(int _num) {
    if (_queSize == capacity()) {
      throw Exception("A fila dupla está cheia");
    }
    // Mover o índice do início da fila uma posição para a esquerda
    // Com o resto da divisão, _front volta ao final do vetor se passar do começo
    _front = index(_front - 1);
    // Adicionar _num ao início da fila
    _nums[_front] = _num;
    _queSize++;
  }

  /* Enfileirar no fim */
  void pushLast(int _num) {
    if (_queSize == capacity()) {
      throw Exception("A fila dupla está cheia");
    }
    // Calcular o índice da posição logo após o último elemento da fila
    int rear = index(_front + _queSize);
    // Adicionar _num ao fim da fila
    _nums[rear] = _num;
    _queSize++;
  }

  /* Desenfileirar do início */
  int popFirst() {
    int _num = peekFirst();
    // Mover o índice do início da fila uma posição para a direita
    _front = index(_front + 1);
    _queSize--;
    return _num;
  }

  /* Desenfileirar do fim */
  int popLast() {
    int _num = peekLast();
    _queSize--;
    return _num;
  }

  /* Consultar o elemento do início */
  int peekFirst() {
    if (isEmpty()) {
      throw Exception("A fila dupla está vazia");
    }
    return _nums[_front];
  }

  /* Consultar o elemento do fim */
  int peekLast() {
    if (isEmpty()) {
      throw Exception("A fila dupla está vazia");
    }
    // Calcular o índice do último elemento da fila
    int last = index(_front + _queSize - 1);
    return _nums[last];
  }

  /* Retornar uma List para impressão */
  List<int> toArray() {
    // Copiar apenas os elementos que estão na fila dupla
    List<int> res = List.filled(_queSize, 0);
    for (int i = 0, j = _front; i < _queSize; i++, j++) {
      res[i] = _nums[index(j)];
    }
    return res;
  }
}

/* Código de teste */
void main() {
  /* Inicializar a fila dupla */
  final ArrayDeque deque = ArrayDeque(10);
  deque.pushLast(3);
  deque.pushLast(2);
  deque.pushLast(5);
  print("deque = ${deque.toArray()}");

  /* Consultar os elementos do início e do fim */
  final int peekFirst = deque.peekFirst();
  print("Elemento do início (peekFirst) = $peekFirst");
  final int peekLast = deque.peekLast();
  print("Elemento do fim (peekLast) = $peekLast");

  /* Enfileirar elementos */
  deque.pushLast(4);
  print("Após enfileirar 4 no fim, deque = ${deque.toArray()}");
  deque.pushFirst(1);
  print("Após enfileirar 1 no início, deque = ${deque.toArray()}");

  /* Desenfileirar elementos das duas extremidades */
  final int popLast = deque.popLast();
  print("Desenfileirado do fim = $popLast, após a remoção, deque = ${deque.toArray()}");
  final int popFirst = deque.popFirst();
  print("Desenfileirado do início = $popFirst, após a remoção, deque = ${deque.toArray()}");

  /* Obter o tamanho da fila dupla */
  final int size = deque.size();
  print("Tamanho da fila dupla = $size");

  /* Verificar se a fila dupla está vazia */
  final bool isEmpty = deque.isEmpty();
  print("A fila dupla está vazia = $isEmpty");
}
