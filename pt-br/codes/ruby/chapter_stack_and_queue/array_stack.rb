=begin
File: array_stack.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Pilha implementada com vetor ###
class ArrayStack
  ### Construtor ###
  def initialize
    @stack = []
  end

  ### Obter o tamanho da pilha ###
  def size
    @stack.length
  end

  ### Verificar se a pilha está vazia ###
  def is_empty?
    @stack.empty?
  end

  ### Empilhar um elemento ###
  def push(item)
    @stack << item
  end

  ### Desempilhar o elemento do topo ###
  def pop
    raise IndexError, 'A pilha está vazia' if is_empty?

    @stack.pop
  end

  ### Consultar o elemento do topo ###
  def peek
    raise IndexError, 'A pilha está vazia' if is_empty?

    @stack.last
  end

  ### Retornar o vetor interno para impressão ###
  def to_array
    @stack
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a pilha
  stack = ArrayStack.new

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
