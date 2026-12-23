=begin
File: queue.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a fila
  # A Thread::Queue nativa do Ruby não permite consultar o início nem percorrer a fila; usar Array como fila
  queue = []

  # Enfileirar elementos
  queue.push(1)
  queue.push(3)
  queue.push(2)
  queue.push(5)
  queue.push(4)
  puts "queue = #{queue}"

  # Consultar o elemento do início
  peek = queue.first
  puts "Elemento do início (peek) = #{peek}"

  # Desenfileirar um elemento
  # Como a fila usa um vetor, Array#shift tem complexidade de tempo O(n)
  pop = queue.shift
  puts "Elemento desenfileirado (pop) = #{pop}"
  puts "Após desenfileirar, queue = #{queue}"

  # Obter o tamanho da fila
  size = queue.length
  puts "Tamanho da fila = #{size}"

  # Verificar se a fila está vazia
  is_empty = queue.empty?
  puts "A fila está vazia = #{is_empty}"
end
