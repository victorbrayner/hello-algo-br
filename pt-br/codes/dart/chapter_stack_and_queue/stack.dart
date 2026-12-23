/**
 * File: stack.dart
 * Created Time: 2023-03-27
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

void main() {
  /* Inicializar a pilha */
  // Dart não tem classe de pilha nativa; usar List como pilha
  final List<int> stack = [];

  /* Empilhar elementos */
  stack.add(1);
  stack.add(3);
  stack.add(2);
  stack.add(5);
  stack.add(4);
  print("stack = $stack");

  /* Consultar o elemento do topo */
  final int peek = stack.last;
  print("Elemento do topo (peek) = $peek");

  /* Desempilhar um elemento */
  final int pop = stack.removeLast();
  print("Elemento desempilhado (pop) = $pop, após desempilhar, stack = $stack");

  /* Obter o tamanho da pilha */
  final int size = stack.length;
  print("Tamanho da pilha = $size");

  /* Verificar se a pilha está vazia */
  final bool isEmpty = stack.isEmpty;
  print("A pilha está vazia = $isEmpty");
}
