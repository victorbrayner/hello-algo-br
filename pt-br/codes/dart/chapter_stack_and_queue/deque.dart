/**
 * File: deque.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

import 'dart:collection';

void main() {
  /* Inicializar a fila dupla */
  final Queue<int> deque = Queue();
  deque.addFirst(3);
  deque.addLast(2);
  deque.addLast(5);
  print("deque = $deque");

  /* Consultar os elementos do início e do fim */
  final int peekFirst = deque.first;
  print("Elemento do início (peekFirst) = $peekFirst");
  final int peekLast = deque.last;
  print("Elemento do fim (peekLast) = $peekLast");

  /* Enfileirar elementos */
  deque.addLast(4);
  print("Após enfileirar 4 no fim, deque = $deque");
  deque.addFirst(1);
  print("Após enfileirar 1 no início, deque = $deque");

  /* Desenfileirar elementos das duas extremidades */
  final int popLast = deque.removeLast();
  print("Desenfileirado do fim = $popLast, após a remoção, deque = $deque");
  final int popFirst = deque.removeFirst();
  print("Desenfileirado do início = $popFirst, após a remoção, deque = $deque");

  /* Obter o tamanho da fila dupla */
  final int size = deque.length;
  print("Tamanho da fila dupla = $size");

  /* Verificar se a fila dupla está vazia */
  final bool isEmpty = deque.isEmpty;
  print("A fila dupla está vazia = $isEmpty");
}
