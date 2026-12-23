/**
 * File: linkedlist_deque.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

/* Nó da lista duplamente encadeada */
class ListNode {
  int val; // Valor do nó
  ListNode? next; // Referência ao próximo nó
  ListNode? prev; // Referência ao nó anterior

  ListNode(this.val, {this.next, this.prev});
}

/* Fila dupla implementada com lista duplamente encadeada */
class LinkedListDeque {
  late ListNode? _front; // Nó cabeça (_front)
  late ListNode? _rear; // Nó cauda (_rear)
  int _queSize = 0; // Tamanho da fila dupla

  LinkedListDeque() {
    this._front = null;
    this._rear = null;
  }

  /* Obter o tamanho da fila dupla */
  int size() {
    return this._queSize;
  }

  /* Verificar se a fila dupla está vazia */
  bool isEmpty() {
    return size() == 0;
  }

  /* Enfileirar em qualquer das extremidades */
  void push(int _num, bool isFront) {
    final ListNode node = ListNode(_num);
    if (isEmpty()) {
      // Se a lista encadeada estiver vazia, fazer _front e _rear apontarem para node
      _front = _rear = node;
    } else if (isFront) {
      // Enfileirar no início
      // Adicionar node ao início da lista encadeada
      _front!.prev = node;
      node.next = _front;
      _front = node; // Atualizar o nó cabeça
    } else {
      // Enfileirar no fim
      // Adicionar node ao final da lista encadeada
      _rear!.next = node;
      node.prev = _rear;
      _rear = node; // Atualizar o nó cauda
    }
    _queSize++; // Atualizar o tamanho da fila dupla
  }

  /* Enfileirar no início */
  void pushFirst(int _num) {
    push(_num, true);
  }

  /* Enfileirar no fim */
  void pushLast(int _num) {
    push(_num, false);
  }

  /* Desenfileirar de qualquer das extremidades */
  int? pop(bool isFront) {
    // Se a fila dupla estiver vazia, retornar null imediatamente
    if (isEmpty()) {
      return null;
    }
    final int val;
    // Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
    if (_queSize == 1) {
      val = _front!.val;
      _front = null;
      _rear = null;
    }
    // Desenfileirar do início
    else if (isFront) {
      val = _front!.val; // Guardar o valor do nó cabeça
      // Remover o nó cabeça
      ListNode? fNext = _front!.next;
      fNext!.prev = null;
      _front!.next = null;
      _front = fNext; // Atualizar o nó cabeça
    // Desenfileirar do fim
    } else {
      val = _rear!.val; // Guardar o valor do nó cauda
      // Remover o nó cauda
      ListNode? rPrev = _rear!.prev;
      rPrev!.next = null;
      _rear!.prev = null;
      _rear = rPrev; // Atualizar o nó cauda
    }
    _queSize--; // Atualizar o tamanho da fila dupla
    return val;
  }

  /* Desenfileirar do início */
  int? popFirst() {
    return pop(true);
  }

  /* Desenfileirar do fim */
  int? popLast() {
    return pop(false);
  }

  /* Consultar o elemento do início */
  int? peekFirst() {
    return _front?.val;
  }

  /* Consultar o elemento do fim */
  int? peekLast() {
    return _rear?.val;
  }

  /* Retornar uma List para impressão */
  List<int> toArray() {
    ListNode? node = _front;
    final List<int> res = [];
    for (int i = 0; i < _queSize; i++) {
      res.add(node!.val);
      node = node.next;
    }
    return res;
  }
}

/* Código de teste */
void main() {
  /* Inicializar a fila dupla */
  final LinkedListDeque deque = LinkedListDeque();
  deque.pushLast(3);
  deque.pushLast(2);
  deque.pushLast(5);
  print("deque = ${deque.toArray()}");

  /* Consultar os elementos do início e do fim */
  int? peekFirst = deque.peekFirst();
  print("Elemento do início (peekFirst) = $peekFirst");
  int? peekLast = deque.peekLast();
  print("Elemento do fim (peekLast) = $peekLast");

  /* Enfileirar elementos */
  deque.pushLast(4);
  print("Após enfileirar 4 no fim, deque = ${deque.toArray()}");
  deque.pushFirst(1);
  print("Após enfileirar 1 no início, deque = ${deque.toArray()}");

  /* Desenfileirar elementos das duas extremidades */
  int? popLast = deque.popLast();
  print("Desenfileirado do fim = $popLast, após a remoção, deque = ${deque.toArray()}");
  int? popFirst = deque.popFirst();
  print("Desenfileirado do início = $popFirst, após a remoção, deque = ${deque.toArray()}");

  /* Obter o tamanho da fila dupla */
  int size = deque.size();
  print("Tamanho da fila dupla = $size");

  /* Verificar se a fila dupla está vazia */
  bool isEmpty = deque.isEmpty();
  print("A fila dupla está vazia = $isEmpty");
}
