=begin
File: stack.rb
Created Time: 2024-04-06
Author: Xuan Khoa Tu Nguyen (ngxktuzkai2000@gmail.com)
=end

### Código de teste ###
if __FILE__ == $0
  # Inicializar a pilha
  # Ruby não tem classe de pilha nativa; usar Array como pilha
  stack = []

  # Empilhar elementos
  stack << 1
  stack << 3
  stack << 2
  stack << 5
  stack << 4
  puts "stack = #{stack}"

  # Consultar o elemento do topo
  peek = stack.last
  puts "Elemento do topo (peek) = #{peek}"

  # Desempilhar um elemento
  pop = stack.pop
  puts "Elemento desempilhado (pop) = #{pop}"
  puts "Após desempilhar, stack = #{stack}"

  # Obter o tamanho da pilha
  size = stack.length
  puts "Tamanho da pilha = #{size}"

  # Verificar se a pilha está vazia
  is_empty = stack.empty?
  puts "A pilha está vazia = #{is_empty}"
end
