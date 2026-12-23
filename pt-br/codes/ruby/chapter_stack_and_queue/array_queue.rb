=begin
File: array_queue.rb
Created Time: 2024-04-05
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Fila implementada com vetor circular ###
class ArrayQueue
  ### Obter o tamanho da fila ###
  attr_reader :size

  ### Construtor ###
  def initialize(size)
    @nums = Array.new(size, 0) # Vetor que armazena os elementos da fila
    @front = 0 # Índice do elemento do início da fila
    @size = 0 # Tamanho da fila
  end

  ### Obter a capacidade da fila ###
  def capacity
    @nums.length
  end

  ### Verificar se a fila está vazia ###
  def is_empty?
    size.zero?
  end

  ### Enfileirar um elemento ###
  def push(num)
    raise IndexError, 'A fila está cheia' if size == capacity

    # Calcular o índice da posição logo após o último elemento da fila
    # Com o resto da divisão, rear volta ao começo do vetor se passar do final
    rear = (@front + size) % capacity
    # Adicionar num ao fim da fila
    @nums[rear] = num
    @size += 1
  end

  ### Desenfileirar do início ###
  def pop
    num = peek
    # Avançar o índice do início da fila em uma posição, voltando ao começo do vetor se passar do final
    @front = (@front + 1) % capacity
    @size -= 1
    num
  end

  ### Consultar o elemento do início ###
  def peek
    raise IndexError, 'A fila está vazia' if is_empty?

    @nums[@front]
  end

  ### Retornar um vetor para impressão ###
  def to_array
    res = Array.new(size, 0)
    j = @front

    for i in 0...size
      res[i] = @nums[j % capacity]
      j += 1
    end

    res
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila
  queue = ArrayQueue.new(10)

  # Enfileirar elementos
  queue.push(1)
  queue.push(3)
  queue.push(2)
  queue.push(5)
  queue.push(4)
  puts "queue = #{queue.to_array}"

  # Consultar o elemento do início
  peek = queue.peek
  puts "Elemento do início (peek) = #{peek}"

  # Desenfileirar um elemento
  pop = queue.pop
  puts "Elemento desenfileirado (pop) = #{pop}"
  puts "Após desenfileirar, queue = #{queue.to_array}"

  # Obter o tamanho da fila
  size = queue.size
  puts "Tamanho da fila = #{size}"

  # Verificar se a fila está vazia
  is_empty = queue.is_empty?
  puts "A fila está vazia = #{is_empty}"

  # Testar o vetor circular
  for i in 0...10
    queue.push(i)
    queue.pop
    puts "Após a rodada de enfileirar e desenfileirar nº #{i}, queue = #{queue.to_array}"
  end
end
