# Exercícios

## Verifique sua compreensão

### Quem sai primeiro da pilha e da fila?

Comece com uma pilha vazia `S` e uma fila vazia `Q`. Execute os mesmos passos em cada uma.

Passo 1. Adicione `A`.
Passo 2. Adicione `B`.
Passo 3. Remova um elemento e anote-o.
Passo 4. Adicione `C`.
Passo 5. Continue removendo e anotando os elementos até a estrutura ficar vazia.

Escreva a ordem em que os elementos saem de `S` e a ordem em que saem de `Q`. Explique a diferença usando “último a entrar, primeiro a sair” ou “primeiro a entrar, primeiro a sair”, conforme o caso.

??? success "Resposta de referência"

    Os elementos saem da pilha `S` na ordem `B, C, A`. Depois de empilhar `A, B`, nessa ordem, desempilhamos primeiro `B`, que foi o último a entrar. Em seguida, empilhamos `C`.
    As duas remoções seguintes retornam `C, A`, nessa ordem. É a regra “último a entrar, primeiro a sair”.

    Os elementos saem da fila `Q` na ordem `A, B, C`. Depois de enfileirar `A, B`, nessa ordem, desenfileiramos primeiro `A`, que foi o primeiro a entrar.
    Em seguida, enfileiramos `C`. As duas remoções seguintes retornam `B, C`, nessa ordem. É a regra “primeiro a entrar, primeiro a sair”.

### E quando o fim da fila ultrapassa o final do vetor?

Uma fila é implementada com um vetor circular de comprimento 5, com índices no intervalo `0–4`.
No momento, `front = 3` e `size = 2`. Os elementos `A, B` da fila estão nos índices 3 e 4, respectivamente.

<!-- numbered-subquestions -->

1. Ao enfileirar `C`, em qual índice ele deve ser armazenado? Qual é o valor de `size` depois disso?
2. Em seguida, desenfileire um elemento. Qual elemento sai e quais são os novos valores de `front` e `size`?
3. Qual é agora a ordem lógica dos elementos, do início ao fim da fila? Para desenfileirar, é preciso mover outros elementos do vetor? Por quê?

??? success "Resposta de referência"

    1. O índice do novo elemento é
        `(front + size) % 5 = (3 + 2) % 5 = 0`;
        portanto, `C` vai para o índice 0. Depois de enfileirar, `size = 3`.

    2. Desenfileirar remove `A`, que está no início da fila. O novo índice do início é
        `(3 + 1) % 5 = 4`; portanto, `front = 4` e `size = 2`.

    3. A ordem lógica dos elementos restantes é `B, C`, com `B` no índice 4 e `C` no índice 0.
        Para desenfileirar, basta avançar `front` e atualizar `size`. No vetor circular, o resto da divisão faz o índice voltar ao começo do vetor;
        por isso, não é preciso deslocar os outros elementos para a frente.

### Operações nas duas extremidades da fila dupla

Aqui, `push_first` adiciona no início e `push_last` adiciona no fim.
Da mesma forma, `pop_first` remove do início e `pop_last` remove do fim.

Começando com uma fila dupla vazia `deq`, execute as operações a seguir, nesta ordem.

1. `push_last(A)`
2. `push_last(B)`
3. `push_first(C)`
4. `pop_last()`
5. `push_last(D)`
6. `pop_first()`

<!-- numbered-subquestions -->

1. Qual elemento cada uma das duas remoções retorna?
2. Depois de todas as operações, quais elementos restam, do início ao fim?
3. Observe os seis passos. Uma fila que só permite adicionar no fim e remover do início consegue executar todos? Se não, indique as operações que ela não consegue executar. Depois, explique se a fila dupla consegue executar os seis e por quê.

??? success "Resposta de referência"

    Depois dos três primeiros passos, a fila dupla contém `[C, A, B]`, do início ao fim.

    <!-- numbered-subquestions -->

    1. `pop_last()` remove `B`. Depois de adicionar `D`, a fila dupla fica no estado `[C, A, D]`.
        Então, `pop_first()` remove `C`.

    2. Os elementos restantes são `[A, D]`.

    3. Uma fila que só permite adicionar no fim e remover do início não consegue executar todas as operações.
        O passo 3, `push_first(C)`, exige adicionar no início. O passo 4, `pop_last()`, exige remover do fim. As duas operações estão fora do que essa fila permite.
        A fila dupla permite adicionar e remover nas duas extremidades; portanto, consegue executar os seis passos.

## Exercícios de programação

### Verificar uma sequência de delimitadores

Dada uma string `s` que contém apenas os três tipos de delimitadores `()`, `[]` e `{}`, use uma pilha para determinar se a sequência é válida.

Para que a sequência seja válida, cada delimitador de fechamento deve ser do mesmo tipo que o delimitador de abertura mais recente ainda sem par,
e nenhum delimitador de abertura pode ficar sem par ao final da varredura. Retorne um valor booleano que indique se a sequência é válida.

??? tip "Dicas"

    1. Considere criar um mapeamento de cada delimitador de fechamento para o delimitador de abertura correspondente.
    2. Ao encontrar um delimitador de fechamento, verifique primeiro se a pilha está vazia. Depois, verifique se o elemento do topo é o par correto.
    3. Ao final da varredura, a pilha também deve estar vazia.

[LeetCode](https://leetcode.com/problems/valid-parentheses/){ .rounded-button .exercise-button target="_blank" rel="noopener noreferrer" }
