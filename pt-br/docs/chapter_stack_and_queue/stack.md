# Pilhas

Uma <u>pilha (*stack*)</u> é uma estrutura de dados linear que segue a regra “último a entrar, primeiro a sair”.

Imagine uma pilha de pratos sobre a mesa. Se você só pode mover um prato por vez, para chegar ao prato de baixo precisa antes retirar, um a um, todos os que estão acima dele. Troque os pratos por elementos de qualquer tipo, como inteiros, caracteres ou objetos, e você tem a estrutura de dados pilha.

Como mostra a figura abaixo, as duas extremidades são chamadas de topo e fundo da pilha. Adicionar um elemento ao topo é empilhar; remover o elemento do topo é desempilhar.

![Regra da pilha: último a entrar, primeiro a sair](stack.assets/stack_operations.svg)

## Operações comuns da pilha

A tabela abaixo lista as operações comuns da pilha. Os nomes dos métodos dependem da linguagem de programação. Aqui usamos os nomes mais conhecidos: `push()`, `pop()` e `peek()`.

<p align="center"> Tabela <id> &nbsp; Complexidade de tempo das operações da pilha </p>

| Método     | Descrição                   | Complexidade de tempo |
| -------- | ---------------------- | ---------- |
| `push()` | Empilha um elemento (adiciona ao topo) | $O(1)$     |
| `pop()`  | Desempilha o elemento do topo           | $O(1)$     |
| `peek()` | Consulta o elemento do topo           | $O(1)$     |

Em geral, você pode usar a classe de pilha que a linguagem de programação já oferece. Se a linguagem não tiver uma classe própria para isso, use um vetor ou uma lista encadeada como pilha e simplesmente ignore as operações que não fazem parte dela.

```snippet
stack_operations
```

??? pythontutor "Visualizar execução"

    @tutor stack_operations_tutor

## Implementação da pilha

Para entender como a pilha funciona por dentro, vamos implementar nossa própria classe de pilha.

A regra “último a entrar, primeiro a sair” só permite adicionar ou remover elementos no topo. Já os vetores e as listas encadeadas permitem inserir e remover em qualquer posição; **por isso, podemos ver a pilha como um vetor ou uma lista encadeada com restrições**. Ao esconder as operações que a pilha não usa, fazemos o vetor ou a lista encadeada se comportar como uma pilha.

### Implementação com lista encadeada

Ao implementar a pilha com uma lista encadeada, podemos tratar o nó cabeça como o topo e o nó cauda como o fundo da pilha.

Como mostra a figura abaixo, para empilhar basta inserir o elemento no início da lista encadeada, técnica conhecida como inserção na cabeça. Para desempilhar, basta remover o nó cabeça.

=== "<1>"
    ![Empilhar e desempilhar com uma lista encadeada](stack.assets/linkedlist_stack_step1.svg)

=== "<2>"
    ![linkedlist_stack_push](stack.assets/linkedlist_stack_step2_push.svg)

=== "<3>"
    ![linkedlist_stack_pop](stack.assets/linkedlist_stack_step3_pop.svg)

O código a seguir implementa a pilha com uma lista encadeada:

```src
[file]{linkedlist_stack}-[class]{linked_list_stack}-[func]{}
```

### Implementação com vetor

Ao implementar a pilha com um vetor, podemos usar o final do vetor como topo. Como mostra a figura abaixo, empilhar corresponde a adicionar um elemento no final do vetor, e desempilhar, a remover o último elemento. As duas operações têm complexidade de tempo $O(1)$.

=== "<1>"
    ![Empilhar e desempilhar com um vetor](stack.assets/array_stack_step1.svg)

=== "<2>"
    ![array_stack_push](stack.assets/array_stack_step2_push.svg)

=== "<3>"
    ![array_stack_pop](stack.assets/array_stack_step3_pop.svg)

Como podemos empilhar elementos sem parar, a pilha pode ficar maior que o vetor. Com um vetor dinâmico, não precisamos cuidar da expansão por conta própria. Veja o código de exemplo:

```src
[file]{array_stack}-[class]{array_stack}-[func]{}
```

## Comparação entre as duas implementações

**Operações disponíveis**

As duas implementações oferecem todas as operações da definição de pilha. O vetor permite também o acesso aleatório, mas isso vai além da definição de pilha e, em geral, não é usado aqui.

**Eficiência de tempo**

Na implementação com vetor, empilhar e desempilhar acontecem em uma região contígua de memória já alocada. Isso proporciona boa localidade de cache e torna as operações rápidas. Porém, se ao empilhar a capacidade do vetor for ultrapassada, ocorre uma expansão, e aquela operação específica passa a ter complexidade de tempo $O(n)$.

A lista encadeada cresce um nó por vez e, por isso, não sofre com a lentidão da expansão do vetor. Por outro lado, empilhar exige inicializar um objeto nó e alterar ponteiros, o que torna a operação relativamente mais lenta. Se o elemento empilhado já for um objeto nó, essa inicialização é dispensada, e a operação fica mais rápida.

Em resumo, quando os elementos são de tipos primitivos, como `int` ou `double`, podemos concluir que:

- A pilha implementada com vetor fica mais lenta quando ocorre uma expansão, mas, como isso é raro, sua eficiência média é maior.
- A pilha implementada com lista encadeada tem tempos de operação mais estáveis.

**Eficiência de espaço**

Ao inicializar uma lista, o sistema aloca uma capacidade inicial, que pode ser maior que a necessária. Além disso, a expansão costuma multiplicar a capacidade por um fator fixo (por exemplo, 2), e a nova capacidade também pode exceder a necessidade real. Portanto, **a pilha implementada com vetor pode desperdiçar algum espaço**.

Já os nós da lista encadeada precisam armazenar também um ponteiro; **por isso, cada nó ocupa mais espaço que um elemento de vetor**.

Assim, não dá para dizer de forma simples qual implementação economiza mais memória: é preciso analisar cada caso.

## Aplicações típicas da pilha

- **Voltar e avançar no navegador, desfazer e refazer em programas**. Sempre que abrimos uma nova página, o navegador empilha a página anterior. Assim, podemos retornar a ela com o botão de voltar, que na prática desempilha essa página. Para oferecer tanto voltar quanto avançar, são necessárias duas pilhas trabalhando em conjunto.
- **Gerenciamento de memória dos programas**. A cada chamada de função, o sistema adiciona ao topo da pilha um quadro de pilha (*stack frame*), que registra o contexto da função. Em uma função recursiva, a fase de descida empilha um quadro a cada chamada, e a fase de retorno vai desempilhando esses quadros.
