=begin
File: linkedlist_deque.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Nó da lista duplamente encadeada ###
class ListNode
  attr_accessor :val
  attr_accessor :next # Referência ao próximo nó
  attr_accessor :prev # Referência ao nó anterior

  ### Construtor ###
  def initialize(val)
    @val = val
  end
end

### Fila dupla implementada com lista duplamente encadeada ###
class LinkedListDeque
  ### Obter o tamanho da fila dupla ###
  attr_reader :size

  ### Construtor ###
  def initialize
    @front = nil  # Nó cabeça (@front)
    @rear = nil   # Nó cauda (@rear)
    @size = 0     # Tamanho da fila dupla
  end

  ### Verificar se a fila dupla está vazia ###
  def is_empty?
    size.zero?
  end

  ### Enfileirar em qualquer das extremidades ###
  def push(num, is_front)
    node = ListNode.new(num)
    # Se a lista encadeada estiver vazia, fazer @front e @rear apontarem para node
    if is_empty?
      @front = @rear = node
    # Enfileirar no início
    elsif is_front
      # Adicionar node ao início da lista encadeada
      @front.prev = node
      node.next = @front
      @front = node # Atualizar o nó cabeça
    # Enfileirar no fim
    else
      # Adicionar node ao final da lista encadeada
      @rear.next = node
      node.prev = @rear
      @rear = node # Atualizar o nó cauda
    end
    @size += 1 # Atualizar o tamanho da fila dupla
  end

  ### Enfileirar no início ###
  def push_first(num)
    push(num, true)
  end

  ### Enfileirar no fim ###
  def push_last(num)
    push(num, false)
  end

  ### Desenfileirar de qualquer das extremidades ###
  def pop(is_front)
    raise IndexError, 'A fila dupla está vazia' if is_empty?

    # Quando a fila dupla tem um único elemento, a cabeça e a cauda apontam para o mesmo nó
    if @size == 1
      val = @front.val
      @front = nil
      @rear = nil
    # Desenfileirar do início
    elsif is_front
      val = @front.val # Guardar o valor do nó cabeça
      # Remover o nó cabeça
      fnext = @front.next
      fnext.prev = nil
      @front.next = nil
      @front = fnext # Atualizar o nó cabeça
    # Desenfileirar do fim
    else
      val = @rear.val # Guardar o valor do nó cauda
      # Remover o nó cauda
      rprev = @rear.prev
      rprev.next = nil
      @rear.prev = nil
      @rear = rprev # Atualizar o nó cauda
    end
    @size -= 1 # Atualizar o tamanho da fila dupla

    val
  end

  ### Desenfileirar do início ###
  def pop_first
    pop(true)
  end

  ### Desenfileirar do fim ###
  def pop_last
    pop(false)
  end

  ### Consultar o elemento do início ###
  def peek_first
    raise IndexError, 'A fila dupla está vazia' if is_empty?

    @front.val
  end

  ### Consultar o elemento do fim ###
  def peek_last
    raise IndexError, 'A fila dupla está vazia' if is_empty?

    @rear.val
  end

  ### Retornar um vetor para impressão ###
  def to_array
    node = @front
    res = Array.new(size, 0)
    for i in 0...size
      res[i] = node.val
      node = node.next
    end
    res
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila dupla
  deque = LinkedListDeque.new
  deque.push_last(3)
  deque.push_last(2)
  deque.push_last(5)
  puts "deque = #{deque.to_array}"

  # Consultar os elementos do início e do fim
  peek_first = deque.peek_first
  puts "Elemento do início (peek_first) = #{peek_first}"
  peek_last = deque.peek_last
  puts "Elemento do fim (peek_last) = #{peek_last}"

  # Enfileirar elementos
  deque.push_last(4)
  puts "Após enfileirar 4 no fim, deque = #{deque.to_array}"
  deque.push_first(1)
  puts "Após enfileirar 1 no início, deque = #{deque.to_array}"

  # Desenfileirar elementos das duas extremidades
  pop_last = deque.pop_last
  puts "Desenfileirado do fim = #{pop_last}, após a remoção, deque = #{deque.to_array}"
  pop_first = deque.pop_first
  puts "Desenfileirado do início = #{pop_first}, após a remoção, deque = #{deque.to_array}"

  # Obter o tamanho da fila dupla
  size = deque.size
  puts "Tamanho da fila dupla = #{size}"

  # Verificar se a fila dupla está vazia
  is_empty = deque.is_empty?
  puts "A fila dupla está vazia = #{is_empty}"
end
