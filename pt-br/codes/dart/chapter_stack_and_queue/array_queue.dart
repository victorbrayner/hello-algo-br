/**
 * File: array_queue.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

/* Fila implementada com vetor circular */
class ArrayQueue {
  late List<int> _nums; // Vetor que armazena os elementos da fila
  late int _front; // Índice do elemento do início da fila
  late int _queSize; // Tamanho da fila

  ArrayQueue(int capacity) {
    _nums = List.filled(capacity, 0);
    _front = _queSize = 0;
  }

  /* Obter a capacidade da fila */
  int capaCity() {
    return _nums.length;
  }

  /* Obter o tamanho da fila */
  int size() {
    return _queSize;
  }

  /* Verificar se a fila está vazia */
  bool isEmpty() {
    return _queSize == 0;
  }

  /* Enfileirar um elemento */
  void push(int _num) {
    if (_queSize == capaCity()) {
      throw Exception("A fila está cheia");
    }
    // Calcular o índice da posição logo após o último elemento da fila
    // Com o resto da divisão, rear volta ao começo do vetor se passar do final
    int rear = (_front + _queSize) % capaCity();
    // Adicionar _num ao fim da fila
    _nums[rear] = _num;
    _queSize++;
  }

  /* Desenfileirar do início */
  int pop() {
    int _num = peek();
    // Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
    _front = (_front + 1) % capaCity();
    _queSize--;
    return _num;
  }

  /* Consultar o elemento do início */
  int peek() {
    if (isEmpty()) {
      throw Exception("A fila está vazia");
    }
    return _nums[_front];
  }

  /* Retornar os elementos da fila em uma List */
  List<int> toArray() {
    // Copiar apenas os elementos que estão na fila
    final List<int> res = List.filled(_queSize, 0);
    for (int i = 0, j = _front; i < _queSize; i++, j++) {
      res[i] = _nums[j % capaCity()];
    }
    return res;
  }
}

/* Código de teste */
void main() {
  /* Inicializar a fila */
  final int capacity = 10;
  final ArrayQueue queue = ArrayQueue(capacity);

  /* Enfileirar elementos */
  queue.push(1);
  queue.push(3);
  queue.push(2);
  queue.push(5);
  queue.push(4);
  print("queue = ${queue.toArray()}");

  /* Consultar o elemento do início */
  final int peek = queue.peek();
  print("Elemento do início (peek) = $peek");

  /* Desenfileirar um elemento */
  final int pop = queue.pop();
  print("Elemento desenfileirado (pop) = $pop, após desenfileirar, queue = ${queue.toArray()}");

  /* Obter o tamanho da fila */
  final int size = queue.size();
  print("Tamanho da fila = $size");

  /* Verificar se a fila está vazia */
  final bool isEmpty = queue.isEmpty();
  print("A fila está vazia = $isEmpty");

  /* Testar o vetor circular */
  for (int i = 0; i < 10; i++) {
    queue.push(i);
    queue.pop();
    print("Após a rodada de enfileirar e desenfileirar nº $i, queue = ${queue.toArray()}");
  }
}
