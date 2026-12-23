=begin
File: linkedlist_queue.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

require_relative '../utils/list_node'

### Fila implementada com lista encadeada ###
class LinkedListQueue
  ### Obter o tamanho da fila ###
  attr_reader :size

  ### Construtor ###
  def initialize
    @front = nil  # Nó cabeça (@front)
    @rear = nil   # Nó cauda (@rear)
    @size = 0
  end

  ### Verificar se a fila está vazia ###
  def is_empty?
    @front.nil?
  end

  ### Enfileirar um elemento ###
  def push(num)
    # Adicionar um nó com num depois do nó cauda
    node = ListNode.new(num)

    # Se a fila estiver vazia, fazer a cabeça e a cauda apontarem para o novo nó
    if @front.nil?
      @front = node
      @rear = node
    # Se a fila não estiver vazia, adicionar o novo nó depois do nó cauda
    else
      @rear.next = node
      @rear = node
    end

    @size += 1
  end

  ### Desenfileirar do início ###
  def pop
    num = peek
    # Remover o nó cabeça
    @front = @front.next
    @size -= 1
    num
  end

  ### Consultar o elemento do início ###
  def peek
    raise IndexError, 'A fila está vazia' if is_empty?

    @front.val
  end

  ### Retornar os elementos da lista encadeada em um vetor ###
  def to_array
    queue = []
    temp = @front
    while temp
      queue << temp.val
      temp = temp.next
    end
    queue
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila
  queue = LinkedListQueue.new

  # Enfileirar elementos
  queue.push(1)
  queue.push(3)
  queue.push(2)
  queue.push(5)
  queue.push(4)
  puts "queue = #{queue.to_array}"

  # Consultar o elemento do início
  peek = queue.peek
  puts "Elemento do início (front) = #{peek}"

  # Desenfileirar um elemento
  pop_front = queue.pop
  puts "Elemento desenfileirado (pop) = #{pop_front}"
  puts "Após desenfileirar, queue = #{queue.to_array}"

  # Obter o tamanho da fila
  size = queue.size
  puts "Tamanho da fila = #{size}"

  # Verificar se a fila está vazia
  is_empty = queue.is_empty?
  puts "A fila está vazia = #{is_empty}"
end
