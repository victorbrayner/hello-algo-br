/**
 * File: linkedlist_queue.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

import '../utils/list_node.dart';

/* Fila implementada com lista encadeada */
class LinkedListQueue {
  ListNode? _front; // Nó cabeça (_front)
  ListNode? _rear; // Nó cauda (_rear)
  int _queSize = 0; // Tamanho da fila

  LinkedListQueue() {
    _front = null;
    _rear = null;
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
    // Adicionar um nó com _num depois do nó cauda
    final node = ListNode(_num);
    // Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
    if (_front == null) {
      _front = node;
      _rear = node;
    } else {
      // Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
      _rear!.next = node;
      _rear = node;
    }
    _queSize++;
  }

  /* Desenfileirar do início */
  int pop() {
    final int _num = peek();
    // Remover o nó cabeça
    _front = _front!.next;
    _queSize--;
    return _num;
  }

  /* Consultar o elemento do início */
  int peek() {
    if (_queSize == 0) {
      throw Exception('A fila está vazia');
    }
    return _front!.val;
  }

  /* Retornar os valores da lista encadeada em uma List */
  List<int> toArray() {
    ListNode? node = _front;
    final List<int> queue = [];
    while (node != null) {
      queue.add(node.val);
      node = node.next;
    }
    return queue;
  }
}

/* Código de teste */
void main() {
  /* Inicializar a fila */
  final queue = LinkedListQueue();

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
}
