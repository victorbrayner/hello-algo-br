# Resumo

### Pontos principais

- A pilha segue a regra “último a entrar, primeiro a sair” e pode ser implementada com um vetor ou uma lista encadeada.
- Quanto ao tempo, a pilha implementada com vetor tem eficiência média maior, mas, durante uma expansão, uma única operação de empilhar passa a ter complexidade de tempo $O(n)$. A implementação com lista encadeada tem tempos de operação mais estáveis.
- Quanto ao espaço, a pilha implementada com vetor pode desperdiçar alguma memória. Por outro lado, um nó da lista encadeada ocupa mais memória que um elemento de vetor.
- A fila segue a regra “primeiro a entrar, primeiro a sair” e também pode ser implementada com um vetor ou uma lista encadeada. Na comparação de tempo e de espaço, valem conclusões parecidas com as da pilha.
- A fila dupla é uma fila com mais liberdade: permite adicionar e remover elementos nas duas extremidades.

### Perguntas e respostas

**P**: Os botões de voltar e avançar do navegador usam uma lista duplamente encadeada?

No fundo, voltar e avançar no navegador é uma aplicação da pilha. Quando você visita uma nova página, ela é adicionada ao topo da pilha; quando clica no botão de voltar, ela é retirada do topo. Com uma fila dupla, fica fácil oferecer algumas operações adicionais, como vimos na seção sobre filas duplas.

**P**: Depois de desempilhar um nó, é preciso liberar a memória dele?

Se você ainda for usar o nó, não libere a memória. Se não precisar mais dele, linguagens como `Java` e `Python` têm coleta de lixo automática e dispensam a liberação manual; em `C` e `C++`, é preciso liberar a memória manualmente.

**P**: A fila dupla parece duas pilhas unidas. Para que ela serve?

Podemos ver a fila dupla como uma combinação de pilha e fila ou como duas pilhas unidas. Ela oferece as operações das duas estruturas; por isso, serve para todas as aplicações da pilha e da fila, com mais flexibilidade.

**P**: Como exatamente funcionam o desfazer (*undo*) e o refazer (*redo*)?

Usamos duas pilhas: a pilha `A` para desfazer e a pilha `B` para refazer.

1. Sempre que o usuário executa uma nova operação, empilhe-a em `A` e esvazie `B`.
2. Quando o usuário escolhe “desfazer”, desempilhe a operação mais recente de `A` e empilhe-a em `B`.
3. Quando o usuário escolhe “refazer”, desempilhe a operação mais recente de `B` e empilhe-a em `A`.
