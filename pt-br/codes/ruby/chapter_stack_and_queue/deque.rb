=begin
File: deque.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila dupla
  # Ruby não tem fila dupla nativa; usar Array como fila dupla
  deque = []

  # Enfileirar elementos
  deque << 2
  deque << 5
  deque << 4
  # Como a fila dupla usa um vetor, Array#unshift tem complexidade de tempo O(n)
  deque.unshift(3)
  deque.unshift(1)
  puts "deque = #{deque}"

  # Consultar os elementos do início e do fim
  peek_first = deque.first
  puts "Elemento do início (peek_first) = #{peek_first}"
  peek_last = deque.last
  puts "Elemento do fim (peek_last) = #{peek_last}"

  # Desenfileirar elementos das duas extremidades
  # Como a fila dupla usa um vetor, Array#shift tem complexidade de tempo O(n)
  pop_front = deque.shift
  puts "Desenfileirado do início (pop_front) = #{pop_front}, após a remoção, deque = #{deque}"
  pop_back = deque.pop
  puts "Desenfileirado do fim (pop_back) = #{pop_back}, após a remoção, deque = #{deque}"

  # Obter o tamanho da fila dupla
  size = deque.length
  puts "Tamanho da fila dupla = #{size}"

  # Verificar se a fila dupla está vazia
  is_empty = size.zero?
  puts "A fila dupla está vazia = #{is_empty}"
end
