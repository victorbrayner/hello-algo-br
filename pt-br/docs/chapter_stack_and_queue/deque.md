# Filas duplas (deques)

Em uma fila comum, só podemos remover elementos no início e adicionar elementos no fim. A <u>fila dupla (*double-ended queue* ou *deque*)</u> é mais flexível: como mostra a figura abaixo, ela permite adicionar e remover elementos nas duas extremidades.

![Operações da fila dupla](deque.assets/deque_operations.svg)

## Operações comuns da fila dupla

A tabela abaixo lista as operações comuns da fila dupla. Os nomes dos métodos dependem da linguagem de programação.

<p align="center"> Tabela <id> &nbsp; Complexidade de tempo das operações da fila dupla </p>

| Método         | Descrição             | Complexidade de tempo |
| -------------- | ---------------- | ---------- |
| `push_first()` | Adiciona um elemento ao início | $O(1)$     |
| `push_last()`  | Adiciona um elemento ao fim | $O(1)$     |
| `pop_first()`  | Remove o elemento do início     | $O(1)$     |
| `pop_last()`   | Remove o elemento do fim     | $O(1)$     |
| `peek_first()` | Consulta o elemento do início     | $O(1)$     |
| `peek_last()`  | Consulta o elemento do fim     | $O(1)$     |

Da mesma forma, você pode usar a classe de fila dupla que a linguagem de programação já oferece:

```snippet
deque_operations
```

??? pythontutor "Visualizar execução"

    @tutor deque_operations_tutor

## Implementação da fila dupla *

A implementação da fila dupla é parecida com a da fila comum: podemos usar uma lista encadeada ou um vetor como estrutura de dados subjacente.

### Implementação com lista duplamente encadeada

Na seção anterior, usamos uma lista simplesmente encadeada para implementar a fila, porque ela facilita remover o nó cabeça (ao desenfileirar) e adicionar um novo nó depois do nó cauda (ao enfileirar).

Na fila dupla, é possível enfileirar e desenfileirar tanto no início quanto no fim. Em outras palavras, precisamos também das mesmas operações na direção oposta. Para isso, usamos uma lista duplamente encadeada como estrutura subjacente.

Como mostra a figura abaixo, tratamos o nó cabeça e o nó cauda da lista duplamente encadeada como o início e o fim da fila dupla e implementamos a adição e a remoção de nós nas duas extremidades.

=== "<1>"
    ![Enfileirar e desenfileirar nas duas extremidades com uma lista encadeada](deque.assets/linkedlist_deque_step1.svg)

=== "<2>"
    ![linkedlist_deque_push_last](deque.assets/linkedlist_deque_step2_push_last.svg)

=== "<3>"
    ![linkedlist_deque_push_first](deque.assets/linkedlist_deque_step3_push_first.svg)

=== "<4>"
    ![linkedlist_deque_pop_last](deque.assets/linkedlist_deque_step4_pop_last.svg)

=== "<5>"
    ![linkedlist_deque_pop_first](deque.assets/linkedlist_deque_step5_pop_first.svg)

O código a seguir implementa a fila dupla:

```src
[file]{linkedlist_deque}-[class]{linked_list_deque}-[func]{}
```

### Implementação com vetor

Como mostra a figura abaixo, assim como na fila implementada com vetor, também podemos usar um vetor circular para implementar a fila dupla.

=== "<1>"
    ![Enfileirar e desenfileirar nas duas extremidades com um vetor](deque.assets/array_deque_step1.svg)

=== "<2>"
    ![array_deque_push_last](deque.assets/array_deque_step2_push_last.svg)

=== "<3>"
    ![array_deque_push_first](deque.assets/array_deque_step3_push_first.svg)

=== "<4>"
    ![array_deque_pop_last](deque.assets/array_deque_step4_pop_last.svg)

=== "<5>"
    ![array_deque_pop_first](deque.assets/array_deque_step5_pop_first.svg)

Partindo da implementação da fila, basta acrescentar os métodos para enfileirar no início e desenfileirar no fim:

```src
[file]{array_deque}-[class]{array_deque}-[func]{}
```

## Aplicações da fila dupla

A fila dupla reúne o comportamento da pilha e o da fila. **Por isso, serve para todas as aplicações das duas e ainda oferece mais liberdade**.

A função “desfazer” dos programas costuma ser implementada com uma pilha: o sistema usa `push` para empilhar cada alteração e `pop` para desfazê-la. No entanto, como os recursos do sistema são limitados, os programas costumam restringir o número de passos que podem ser desfeitos (por exemplo, guardando apenas $50$). Quando a pilha passa de $50$ passos, o programa precisa remover o mais antigo, que está no fundo da pilha (o início da fila). **Mas a pilha não oferece essa operação; nesse caso, é preciso trocá-la por uma fila dupla**. Observe que a lógica central de “desfazer” continua seguindo a regra “último a entrar, primeiro a sair” da pilha; a fila dupla apenas dá mais flexibilidade para implementar a lógica adicional.
