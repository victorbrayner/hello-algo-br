=begin
File: array_deque.rb
Created Time: 2024-04-05
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Fila dupla implementada com vetor circular ###
class ArrayDeque
  ### Obter o tamanho da fila dupla ###
  attr_reader :size

  ### Construtor ###
  def initialize(capacity)
    @nums = Array.new(capacity, 0)
    @front = 0
    @size = 0
  end

  ### Obter a capacidade da fila dupla ###
  def capacity
    @nums.length
  end

  ### Verificar se a fila dupla está vazia ###
  def is_empty?
    size.zero?
  end

  ### Enfileirar no início ###
  def push_first(num)
    if size == capacity
      puts 'A fila dupla está cheia'
      return
    end

    # Mover o índice do início da fila uma posição para a esquerda
    # Com o resto da divisão, front volta ao final do vetor se passar do começo
    @front = index(@front - 1)
    # Adicionar num ao início da fila
    @nums[@front] = num
    @size += 1
  end

  ### Enfileirar no fim ###
  def push_last(num)
    if size == capacity
      puts 'A fila dupla está cheia'
      return
    end

    # Calcular o índice da posição logo após o último elemento da fila
    rear = index(@front + size)
    # Adicionar num ao fim da fila
    @nums[rear] = num
    @size += 1
  end

  ### Desenfileirar do início ###
  def pop_first
    num = peek_first
    # Avançar o índice do início da fila em uma posição
    @front = index(@front + 1)
    @size -= 1
    num
  end

  ### Desenfileirar do fim ###
  def pop_last
    num = peek_last
    @size -= 1
    num
  end

  ### Consultar o elemento do início ###
  def peek_first
    raise IndexError, 'A fila dupla está vazia' if is_empty?

    @nums[@front]
  end

  ### Consultar o elemento do fim ###
  def peek_last
    raise IndexError, 'A fila dupla está vazia' if is_empty?

    # Calcular o índice do último elemento da fila
    last = index(@front + size - 1)
    @nums[last]
  end

  ### Retornar um vetor para impressão ###
  def to_array
    # Copiar apenas os elementos que estão na fila dupla
    res = []
    for i in 0...size
      res << @nums[index(@front + i)]
    end
    res
  end

  private

  ### Calcular o índice no vetor circular ###
  def index(i)
    # Com o resto da divisão, ligar o final do vetor ao começo
    # Quando i passa do final do vetor, volta ao começo
    # Quando i passa do começo do vetor, volta ao final
    (i + capacity) % capacity
  end
end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila dupla
  deque = ArrayDeque.new(10)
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
