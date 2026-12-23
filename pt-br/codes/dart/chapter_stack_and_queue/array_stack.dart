/**
 * File: array_stack.dart
 * Created Time: 2023-03-28
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

/* Pilha implementada com vetor */
class ArrayStack {
  late List<int> _stack;
  ArrayStack() {
    _stack = [];
  }

  /* Obter o tamanho da pilha */
  int size() {
    return _stack.length;
  }

  /* Verificar se a pilha está vazia */
  bool isEmpty() {
    return _stack.isEmpty;
  }

  /* Empilhar um elemento */
  void push(int _num) {
    _stack.add(_num);
  }

  /* Desempilhar o elemento do topo */
  int pop() {
    if (isEmpty()) {
      throw Exception("A pilha está vazia");
    }
    return _stack.removeLast();
  }

  /* Consultar o elemento do topo */
  int peek() {
    if (isEmpty()) {
      throw Exception("A pilha está vazia");
    }
    return _stack.last;
  }

  /* Retornar a lista interna da pilha */
  List<int> toArray() => _stack;
}

/* Código de teste */
void main() {
  /* Inicializar a pilha */
  final ArrayStack stack = ArrayStack();

  /* Empilhar elementos */
  stack.push(1);
  stack.push(3);
  stack.push(2);
  stack.push(5);
  stack.push(4);
  print("stack = ${stack.toArray()}");

  /* Consultar o elemento do topo */
  final int peek = stack.peek();
  print("Elemento do topo (peek) = $peek");

  /* Desempilhar um elemento */
  final int pop = stack.pop();
  print("Elemento desempilhado (pop) = $pop, após desempilhar, stack = ${stack.toArray()}");

  /* Obter o tamanho da pilha */
  final int size = stack.size();
  print("Tamanho da pilha = $size");

  /* Verificar se a pilha está vazia */
  final bool isEmpty = stack.isEmpty();
  print("A pilha está vazia = $isEmpty");
}
