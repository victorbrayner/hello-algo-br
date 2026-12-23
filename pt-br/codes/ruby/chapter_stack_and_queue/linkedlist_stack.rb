=begin
File: linkedlist_stack.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

require_relative '../utils/list_node'

### Pilha implementada com lista encadeada ###
class LinkedListStack
  attr_reader :size

  ### Construtor ###
  def initialize
    @size = 0
  end

  ### Verificar se a pilha está vazia ###
  def is_empty?
    @peek.nil?
  end

  ### Empilhar um elemento ###
  def push(val)
    node = ListNode.new(val)
    node.next = @peek
    @peek = node
    @size += 1
  end

  ### Desempilhar o elemento do topo ###
  def pop
    num = peek
    @peek = @peek.next
    @size -= 1
    num
  end

  ### Consultar o elemento do topo ###
  def peek
    raise IndexError, 'A pilha está vazia' if is_empty?

    @peek.val
  end

  ### Retornar os elementos da lista encadeada em um vetor ###
  def to_array
    arr = []
    node = @peek
    while node
      arr << node.val
      node = node.next
    end
    arr.reverse
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a pilha
  stack = LinkedListStack.new

  # Empilhar elementos
  stack.push(1)
  stack.push(3)
  stack.push(2)
  stack.push(5)
  stack.push(4)
  puts "stack = #{stack.to_array}"

  # Consultar o elemento do topo
  peek = stack.peek
  puts "Elemento do topo (peek) = #{peek}"

  # Desempilhar um elemento
  pop = stack.pop
  puts "Elemento desempilhado (pop) = #{pop}"
  puts "Após desempilhar, stack = #{stack.to_array}"

  # Obter o tamanho da pilha
  size = stack.size
  puts "Tamanho da pilha = #{size}"

  # Verificar se a pilha está vazia
  is_empty = stack.is_empty?
  puts "A pilha está vazia = #{is_empty}"
end
