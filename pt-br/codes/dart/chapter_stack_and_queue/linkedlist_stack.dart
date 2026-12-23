/**
 * File: linkedlist_stack.dart
 * Created Time: 2023-03-27
 * Author: liuyuxin (gvenusleo@gmail.com)
 */

import '../utils/list_node.dart';

/* Pilha implementada com lista encadeada */
class LinkedListStack {
  ListNode? _stackPeek; // Usar o nó cabeça como topo da pilha
  int _stkSize = 0; // Tamanho da pilha

  LinkedListStack() {
    _stackPeek = null;
  }

  /* Obter o tamanho da pilha */
  int size() {
    return _stkSize;
  }

  /* Verificar se a pilha está vazia */
  bool isEmpty() {
    return _stkSize == 0;
  }

  /* Empilhar um elemento */
  void push(int _num) {
    final ListNode node = ListNode(_num);
    node.next = _stackPeek;
    _stackPeek = node;
    _stkSize++;
  }

  /* Desempilhar o elemento do topo */
  int pop() {
    final int _num = peek();
    _stackPeek = _stackPeek!.next;
    _stkSize--;
    return _num;
  }

  /* Consultar o elemento do topo */
  int peek() {
    if (_stackPeek == null) {
      throw Exception("A pilha está vazia");
    }
    return _stackPeek!.val;
  }

  /* Retornar os elementos da lista encadeada em uma List */
  List<int> toList() {
    ListNode? node = _stackPeek;
    List<int> list = [];
    while (node != null) {
      list.add(node.val);
      node = node.next;
    }
    list = list.reversed.toList();
    return list;
  }
}

/* Código de teste */
void main() {
  /* Inicializar a pilha */
  final LinkedListStack stack = LinkedListStack();

  /* Empilhar elementos */
  stack.push(1);
  stack.push(3);
  stack.push(2);
  stack.push(5);
  stack.push(4);
  print("stack = ${stack.toList()}");

  /* Consultar o elemento do topo */
  final int peek = stack.peek();
  print("Elemento do topo (peek) = $peek");

  /* Desempilhar um elemento */
  final int pop = stack.pop();
  print("Elemento desempilhado (pop) = $pop, após desempilhar, stack = ${stack.toList()}");

  /* Obter o tamanho da pilha */
  final int size = stack.size();
  print("Tamanho da pilha = $size");

  /* Verificar se a pilha está vazia */
  final bool isEmpty = stack.isEmpty();
  print("A pilha está vazia = $isEmpty");
}
