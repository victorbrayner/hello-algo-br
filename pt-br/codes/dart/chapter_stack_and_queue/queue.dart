/**
 * File: queue.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

import 'dart:collection';

void main() {
  /* Inicializar a fila */
  // Em Dart, a classe Queue é uma fila dupla, normalmente usada como fila
  final Queue<int> queue = Queue();

  /* Enfileirar elementos */
  queue.add(1);
  queue.add(3);
  queue.add(2);
  queue.add(5);
  queue.add(4);
  print("queue = $queue");

  /* Consultar o elemento do início */
  final int peek = queue.first;
  print("Elemento do início (peek) = $peek");

  /* Desenfileirar um elemento */
  final int pop = queue.removeFirst();
  print("Elemento desenfileirado (pop) = $pop, após desenfileirar, queue = $queue");

  /* Obter o tamanho da fila */
  final int size = queue.length;
  print("Tamanho da fila = $size");

  /* Verificar se a fila está vazia */
  final bool isEmpty = queue.isEmpty;
  print("A fila está vazia = $isEmpty");
}
