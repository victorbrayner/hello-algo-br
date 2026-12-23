# Filas

Uma <u>fila (*queue*)</u> é uma estrutura de dados linear que segue a regra “primeiro a entrar, primeiro a sair”. Como o nome sugere, ela imita uma fila de pessoas: quem chega entra no fim, e quem está no início sai, um de cada vez.

Como mostra a figura abaixo, as duas extremidades são chamadas de início e fim da fila. Adicionar um elemento ao fim é enfileirar; remover o elemento do início é desenfileirar.

![Regra da fila: primeiro a entrar, primeiro a sair](queue.assets/queue_operations.svg)

## Operações comuns da fila

A tabela abaixo lista as operações comuns da fila. Os nomes dos métodos podem variar de uma linguagem de programação para outra. Aqui usamos os mesmos nomes da pilha.

<p align="center"> Tabela <id> &nbsp; Complexidade de tempo das operações da fila </p>

| Método   | Descrição                         | Complexidade de tempo |
| -------- | ---------------------------- | ---------- |
| `push()` | Enfileira um elemento, ou seja, adiciona-o ao fim da fila | $O(1)$     |
| `pop()`  | Desenfileira o elemento do início                 | $O(1)$     |
| `peek()` | Consulta o elemento do início                 | $O(1)$     |

Você pode usar a classe de fila que a linguagem de programação já oferece:

```snippet
queue_operations
```

??? pythontutor "Visualizar execução"

    @tutor queue_operations_tutor

## Implementação da fila

Para implementar uma fila, precisamos de uma estrutura de dados que permita adicionar elementos em uma extremidade e removê-los da outra. Tanto a lista encadeada quanto o vetor atendem a esse requisito.

### Implementação com lista encadeada

Como mostra a figura abaixo, podemos tratar o nó cabeça e o nó cauda da lista encadeada como o início e o fim da fila, respectivamente. No fim só é permitido adicionar nós; no início, só remover.

=== "<1>"
    ![Enfileirar e desenfileirar com uma lista encadeada](queue.assets/linkedlist_queue_step1.svg)

=== "<2>"
    ![linkedlist_queue_push](queue.assets/linkedlist_queue_step2_push.svg)

=== "<3>"
    ![linkedlist_queue_pop](queue.assets/linkedlist_queue_step3_pop.svg)

O código a seguir implementa a fila com uma lista encadeada:

```src
[file]{linkedlist_queue}-[class]{linked_list_queue}-[func]{}
```

### Implementação com vetor

Remover o primeiro elemento de um vetor tem complexidade de tempo $O(n)$, o que tornaria a operação de desenfileirar ineficiente. Mas podemos evitar esse problema com uma ideia engenhosa.

Usamos uma variável `front` para guardar o índice do elemento do início da fila e uma variável `size` para registrar o tamanho da fila. Definimos `rear = front + size`; assim, `rear` aponta para a posição logo após o último elemento da fila.

Com esse esquema, **os elementos da fila ocupam o intervalo fechado `[front, rear - 1]` do vetor**. A figura abaixo mostra como cada operação funciona.

- Enfileirar: atribua o novo elemento à posição de índice `rear` e aumente `size` em 1.
- Desenfileirar: apenas aumente `front` em 1 e diminua `size` em 1.

Como se vê, enfileirar e desenfileirar exigem um número fixo de passos, sem deslocar nenhum elemento. Por isso, as duas operações têm complexidade de tempo $O(1)$.

=== "<1>"
    ![Enfileirar e desenfileirar com um vetor](queue.assets/array_queue_step1.svg)

=== "<2>"
    ![array_queue_push](queue.assets/array_queue_step2_push.svg)

=== "<3>"
    ![array_queue_pop](queue.assets/array_queue_step3_pop.svg)

Talvez você tenha notado um problema: à medida que enfileiramos e desenfileiramos, `front` e `rear` se movem para a direita, **e, quando chegam ao final do vetor, não podem mais avançar**. Para resolver isso, podemos tratar o vetor como um vetor circular, em que o final se liga ao começo.

Em um vetor circular, sempre que `front` ou `rear` ultrapassa o final, volta ao começo do vetor e continua dali. Esse comportamento periódico pode ser obtido com a operação de resto da divisão, como mostra o código a seguir:

```src
[file]{array_queue}-[class]{array_queue}-[func]{}
```

A fila implementada acima ainda tem uma limitação: sua capacidade é fixa. Não é difícil resolver isso: basta trocar o vetor por um vetor dinâmico, que permite a expansão. Se tiver interesse, tente implementar por conta própria.

A comparação entre as duas implementações leva às mesmas conclusões vistas para a pilha.

## Aplicações típicas da fila

- **Pedidos no Taobao**. Quando alguém faz uma compra no Taobao, grande site chinês de comércio eletrônico, o pedido entra em uma fila, e o sistema processa os pedidos por ordem de chegada. No Dia dos Solteiros, a maior data de promoções da China, um volume enorme de pedidos chega em pouco tempo, e a alta concorrência se torna um grande desafio para a engenharia.
- **Tarefas à espera de atendimento**. A fila mantém a ordem em qualquer situação em que quem chega primeiro é atendido primeiro, como os trabalhos enviados a uma impressora ou os pedidos na cozinha de um restaurante.
