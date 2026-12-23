# Glossário da edição pt-BR

Termos obrigatórios na tradução, na mesma ordem da [tabela de terminologia original](../docs/chapter_appendix/terminology.md). Em caso de dúvida sobre o sentido, vale o chinês.

**Situação: aprovado em 22/12/2026, depois de conferido na literatura.** Para mudar um termo, abra um pull request que altere esta tabela e explique o motivo.

A coluna **Não usar** lista formas que evitamos por consistência; várias são corretas e aparecem em bons livros. A coluna **Apoio** indica o que a consulta encontrou (ver [método](#como-os-termos-foram-conferidos)):

| Apoio | Significado |
| --- | --- |
| amplo | Forma predominante, ou a única encontrada em várias fontes |
| dividido | Há outra forma de uso relevante; a escolha é nossa |
| pouco | Encontrada em poucas fontes, sem concorrente forte |
| convenção | Não encontrada nas fontes; proposta nossa |
| geral | Vocabulário corrente, sem disputa; não foi contado |

| Inglês | Chinês | Português | Não usar | Apoio | Nota |
| --- | --- | --- | --- | --- | --- |
| algorithm | 算法 | algoritmo |  | amplo |  |
| data structure | 数据结构 | estrutura de dados |  | amplo |  |
| code | 代码 | código |  | geral |  |
| file | 文件 | arquivo | ficheiro | amplo |  |
| function | 函数 | função |  | amplo |  |
| method | 方法 | método |  | geral |  |
| variable | 变量 | variável |  | amplo |  |
| asymptotic complexity analysis | 渐近复杂度分析 | análise assintótica de complexidade |  | pouco |  |
| time complexity | 时间复杂度 | complexidade de tempo | complexidade temporal | dividido | "Consumo de tempo" é o usual no IME-USP. |
| space complexity | 空间复杂度 | complexidade de espaço | complexidade espacial | pouco |  |
| loop | 循环 | laço | ciclo, loop | dividido |  |
| iteration | 迭代 | iteração |  | amplo |  |
| recursion | 递归 | recursão | recursividade | amplo |  |
| tail recursion | 尾递归 | recursão de cauda |  | pouco |  |
| recursion tree | 递归树 | árvore de recursão |  | pouco |  |
| big-$O$ notation | 大 $O$ 记号 | notação $O$ | notação big-$O$, notação O-grande | dividido | Pode citar "big-O" na primeira ocorrência. |
| asymptotic upper bound | 渐近上界 | limite superior assintótico |  | pouco |  |
| sign-magnitude | 原码 | sinal e magnitude | sinal-magnitude | pouco |  |
| 1’s complement | 反码 | complemento de 1 | complemento de um | pouco |  |
| 2’s complement | 补码 | complemento de 2 | complemento de dois | pouco |  |
| array | 数组 | vetor | array, arranjo | amplo | Na primeira ocorrência do livro: "vetor (*array*)". Para duas dimensões, "matriz". |
| index | 索引 | índice |  | amplo |  |
| linked list | 链表 | lista encadeada | lista ligada | dividido | "Lista ligada" também é correta e muito usada. |
| linked list node, list node | 链表节点 | nó da lista encadeada, nó de lista | nodo, célula | dividido | Feofiloff e Ziviani usam "célula". |
| head node | 头节点 | nó cabeça | célula cabeça | dividido | É o primeiro nó da lista. "Célula cabeça" costuma indicar um nó sentinela, sem dado. |
| tail node | 尾节点 | nó cauda |  | dividido | Também é o último nó da lista; diga "último nó (cauda)" na primeira ocorrência. |
| list | 列表 | lista |  | geral |  |
| dynamic array | 动态数组 | vetor dinâmico | array dinâmico | convenção |  |
| hard disk | 硬盘 | disco rígido |  | pouco |  |
| random-access memory (RAM) | 内存 | memória RAM |  | amplo |  |
| cache memory | 缓存 | memória cache |  | amplo |  |
| cache miss | 缓存未命中 | falta de cache (*cache miss*) | falha de cache | dividido | O mais comum é manter "miss" em inglês. |
| cache hit rate | 缓存命中率 | taxa de acerto do cache | hit rate | convenção |  |
| stack | 栈 | pilha |  | amplo |  |
| top of the stack | 栈顶 | topo da pilha |  | amplo |  |
| bottom of the stack | 栈底 | fundo da pilha | base da pilha | pouco |  |
| queue | 队列 | fila |  | amplo |  |
| double-ended queue | 双向队列 | fila dupla (*deque*) |  | pouco |  |
| front of the queue | 队首 | início da fila | frente da fila | pouco |  |
| rear of the queue | 队尾 | fim da fila | final da fila | pouco |  |
| hash table | 哈希表 | tabela hash | tabela de espalhamento, tabela de dispersão | amplo | Citar "tabela de espalhamento" na primeira ocorrência. |
| hash set | 哈希集合 | conjunto hash |  | convenção |  |
| bucket | 桶 | bucket | balde | pouco | Na primeira ocorrência: "bucket (compartimento)". |
| hash function | 哈希函数 | função hash | função de espalhamento | amplo |  |
| hash collision | 哈希冲突 | colisão de hash | conflito de hash | amplo |  |
| load factor | 负载因子 | fator de carga |  | amplo |  |
| separate chaining | 链式地址 | encadeamento separado | encadeamento exterior | pouco | "Encadeamento", sozinho, é amplamente usado. |
| open addressing | 开放寻址 | endereçamento aberto |  | amplo |  |
| linear probing | 线性探测 | sondagem linear | tentativa linear | amplo |  |
| lazy deletion | 懒删除 | remoção preguiçosa (*lazy deletion*) |  | convenção |  |
| binary tree | 二叉树 | árvore binária |  | geral |  |
| tree node | 树节点 | nó da árvore |  | geral |  |
| left-child node | 左子节点 | filho esquerdo |  | amplo |  |
| right-child node | 右子节点 | filho direito |  | amplo |  |
| parent node | 父节点 | nó pai |  | amplo |  |
| left subtree | 左子树 | subárvore esquerda | sub-árvore | amplo |  |
| right subtree | 右子树 | subárvore direita | sub-árvore | amplo |  |
| root node | 根节点 | nó raiz |  | amplo |  |
| leaf node | 叶节点 | nó folha |  | amplo |  |
| edge | 边 | aresta |  | amplo |  |
| level | 层 | nível |  | amplo |  |
| degree | 度 | grau |  | amplo |  |
| height | 高度 | altura |  | amplo |  |
| depth | 深度 | profundidade |  | amplo |  |
| perfect binary tree | 完美二叉树 | árvore binária cheia | árvore binária perfeita | dividido | Todos os níveis preenchidos. Ver "Árvores binárias" abaixo. |
| complete binary tree | 完全二叉树 | árvore binária completa |  | dividido | Só o último nível pode estar incompleto, preenchido da esquerda para a direita. Ver abaixo. |
| full binary tree | 完满二叉树 | árvore estritamente binária | árvore binária própria | amplo | Todo nó tem zero ou dois filhos. |
| balanced binary tree | 平衡二叉树 | árvore binária balanceada | árvore equilibrada | amplo |  |
| binary search tree | 二叉搜索树 | árvore binária de busca | árvore binária de pesquisa | amplo |  |
| AVL tree | AVL 树 | árvore AVL |  | geral |  |
| red-black tree | 红黑树 | árvore rubro-negra | árvore vermelho-preta | amplo |  |
| level-order traversal | 层序遍历 | percurso em nível |  | amplo |  |
| breadth-first traversal | 广度优先遍历 | percurso em largura |  | pouco |  |
| depth-first traversal | 深度优先遍历 | percurso em profundidade |  | pouco |  |
| pre-order traversal | 前序遍历 | percurso em pré-ordem |  | amplo |  |
| in-order traversal | 中序遍历 | percurso in-ordem | em ordem | dividido | Também se usa "em-ordem" e "ordem simétrica". |
| post-order traversal | 后序遍历 | percurso em pós-ordem |  | amplo |  |
| balanced binary search tree | 平衡二叉搜索树 | árvore binária de busca balanceada |  | amplo |  |
| balance factor | 平衡因子 | fator de balanceamento |  | pouco |  |
| heap | 堆 | heap | monte | amplo | Masculino: "o heap". |
| max heap | 大顶堆 | max-heap | heap máximo | amplo | Explicar na primeira ocorrência: "max-heap (heap de máximo)". |
| min heap | 小顶堆 | min-heap | heap mínimo | amplo |  |
| priority queue | 优先队列 | fila de prioridade | fila priorizada | amplo |  |
| heapify | 堆化 | *heapify* | heapificar | amplo | Para o ato: "construir o heap", "restaurar a propriedade do heap". |
| top-$k$ problem | Top-$k$ 问题 | problema top-$k$ |  | geral |  |
| graph | 图 | grafo |  | geral |  |
| vertex | 顶点 | vértice |  | amplo |  |
| undirected graph | 无向图 | grafo não direcionado | grafo não dirigido | dividido |  |
| directed graph | 有向图 | grafo direcionado | grafo dirigido | dividido | "Dígrafo" também é comum; pode citar. |
| connected graph | 连通图 | grafo conexo | grafo conectado | amplo |  |
| disconnected graph | 非连通图 | grafo desconexo | grafo desconectado | pouco |  |
| weighted graph | 有权图 | grafo ponderado | grafo valorado | dividido | "Com pesos" também se usa. |
| adjacency | 邻接 | adjacência |  | amplo |  |
| path | 路径 | caminho |  | amplo |  |
| in-degree | 入度 | grau de entrada |  | pouco |  |
| out-degree | 出度 | grau de saída |  | amplo |  |
| adjacency matrix | 邻接矩阵 | matriz de adjacência |  | pouco |  |
| adjacency list | 邻接表 | lista de adjacência |  | amplo |  |
| breadth-first search | 广度优先搜索 | busca em largura (BFS) |  | amplo |  |
| depth-first search | 深度优先搜索 | busca em profundidade (DFS) |  | amplo |  |
| binary search | 二分查找 | busca binária | pesquisa binária | amplo |  |
| searching algorithm | 搜索算法 | algoritmo de busca |  | geral |  |
| sorting algorithm | 排序算法 | algoritmo de ordenação |  | geral |  |
| selection sort | 选择排序 | ordenação por seleção (*selection sort*) |  | dividido |  |
| bubble sort | 冒泡排序 | *bubble sort* (método da bolha) | ordenação por bolha | amplo |  |
| insertion sort | 插入排序 | ordenação por inserção (*insertion sort*) |  | dividido |  |
| quick sort | 快速排序 | *quicksort* | ordenação rápida | amplo |  |
| merge sort | 归并排序 | *merge sort* (ordenação por intercalação) |  | dividido | A operação *merge* é "intercalar". |
| heap sort | 堆排序 | *heapsort* |  | amplo |  |
| bucket sort | 桶排序 | *bucket sort* | ordenação por baldes | amplo |  |
| counting sort | 计数排序 | ordenação por contagem (*counting sort*) |  | dividido |  |
| radix sort | 基数排序 | *radix sort* | ordenação digital | amplo |  |
| divide and conquer | 分治 | divisão e conquista | dividir para conquistar | amplo |  |
| hanota problem | 汉诺塔问题 | problema das Torres de Hanói |  | pouco |  |
| backtracking algorithm | 回溯算法 | algoritmo de *backtracking* |  | amplo | Na primeira ocorrência: "backtracking (retrocesso)". |
| constraint | 约束 | restrição |  | amplo |  |
| solution | 解 | solução |  | amplo |  |
| state | 状态 | estado |  | geral |  |
| pruning | 剪枝 | poda |  | pouco |  |
| permutations problem | 全排列问题 | problema das permutações |  | amplo |  |
| subset-sum problem | 子集和问题 | problema da soma de subconjuntos |  | pouco |  |
| $n$-queens problem | $n$ 皇后问题 | problema das $n$ rainhas | n damas | pouco |  |
| dynamic programming | 动态规划 | programação dinâmica |  | amplo |  |
| initial state | 初始状态 | estado inicial |  | geral |  |
| state-transition equation | 状态转移方程 | equação de transição de estado |  | convenção | Na primeira ocorrência, ligar a "relação de recorrência", que é o termo corrente. |
| knapsack problem | 背包问题 | problema da mochila |  | amplo | 0-1: "mochila 0-1 (booleana)". *Unbounded*: "mochila ilimitada". |
| edit distance problem | 编辑距离问题 | problema da distância de edição |  | pouco |  |
| greedy algorithm | 贪心算法 | algoritmo guloso | algoritmo ganancioso | amplo |  |

## Operações

| Inglês | Português |
| --- | --- |
| push / pop (pilha) | empilhar / desempilhar |
| enqueue / dequeue | enfileirar / desenfileirar |
| peek | consultar o elemento do topo ou do início |
| traverse | percorrer |
| merge | intercalar (o ato: intercalação) |
| swap | trocar |
| overflow | *overflow* (estouro) |

Nomes de métodos no código, como `push()` e `peek()`, não são traduzidos.

## Árvores binárias

É onde a literatura brasileira mais diverge, e onde traduzir ao pé da letra engana.

| Conceito (chinês) | Usamos | O que aparece nas fontes |
| --- | --- | --- |
| 完美二叉树: todos os níveis preenchidos | cheia | "Cheia" em notas da UFF, UFG e UFU; uma aula da Unicamp chama de "completa". **"Perfeita" não apareceu em nenhuma fonte.** |
| 完全二叉树: preenchida da esquerda para a direita | completa | "Completa" no Ziviani (heaps); "quase completa" no Feofiloff e em textos da USP, UFSCar, UFPR e Unicamp. Notas da UFF e UFG usam "completa" para outra coisa: folhas nos dois últimos níveis. |
| 完满二叉树: zero ou dois filhos | estritamente binária | Mesma forma na UFF, UFG, UFU e UFPR. |

Como "completa" tem mais de um sentido, **defina o termo sempre que o capítulo o usar pela primeira vez** e, na definição, mencione "quase completa".

## Formas concorrentes

Número de fontes em que cada forma aparece, de um total de 25. Uma fonte pode usar mais de uma.

| Conceito | Forma escolhida | Outras |
| --- | --- | --- |
| array | vetor: 20 | array: 9; arranjo: 4 |
| linked list | lista encadeada: 7 | lista ligada: 9 |
| loop | laço: 7 | loop: 6 |
| hash table | tabela hash: 7 | tabela de espalhamento: 4; de dispersão: 1 |
| hash function | função hash: 9 | de espalhamento: 3; de transformação: 2 |
| bubble sort | *bubble sort*: 6 | bolha: 1 (como "método da bolha") |
| merge sort | *merge sort*: 9 | ordenação por intercalação: 5 |
| counting sort | *counting sort*: 6 | ordenação por contagem: 2 |
| radix sort | *radix sort*: 7 | ordenação digital: 2 |
| max heap | max-heap: 7 | heap máximo: 1 |
| traversal | percurso: 13 | varredura: 5; caminhamento: 3 |
| greedy | guloso: 9 | ganancioso: 0 |
| directed graph | direcionado: 3 | dirigido: 3; dígrafo: 4 |
| heap (gênero) | o heap: 10 | a heap: 3 |

Em *merge sort* e *counting sort* a forma em inglês é a mais frequente. Na ordenação por contagem damos o português primeiro, como na seleção e na inserção.

## Como os termos foram conferidos

Em 22/12/2026, contamos as variantes em cerca de 500 mil palavras de livros, transparências e notas de aula de acesso aberto, agrupadas em 25 fontes (autor ou disciplina). Entre elas:

- Paulo Feofiloff (IME-USP): [Projeto de algoritmos](https://www.ime.usp.br/~pf/algoritmos/), [algoritmos para grafos](https://www.ime.usp.br/~pf/algoritmos_para_grafos/), [análise de algoritmos](https://www.ime.usp.br/~pf/analise_de_algoritmos/)
- Nivio Ziviani (UFMG): transparências oficiais de *Projeto de Algoritmos*, como o [capítulo de ordenação](https://homepages.dcc.ufmg.br/~nivio/livros/algoritmos/cap4/slides/pascal/completo4/cap4.pdf)
- Castilho, Silva e Weingaertner (UFPR): [Algoritmos e Estruturas de Dados 1](https://www.inf.ufpr.br/marcos/livro_alg1/livro_alg1.pdf)
- Mota (USP): [notas de análise de algoritmos e estruturas de dados](https://ime.usp.br/~mota/bookFiles/livro_AAED.pdf)
- Rafael Schouery (Unicamp): [transparências de MC202](https://www.ic.unicamp.br/en/~rafael/cursos/2s2018/mc202/index.html)
- Árvores: [UFF](https://braganholo.github.io/material/ed/03-ArvoresBinarias.pdf), [UFG](https://ww2.inf.ufg.br/~hebert/disc/aed1/AED1_10_Arvores.pdf)
- Arquitetura (cache e representação numérica): notas da Unicamp, da PUCRS e a [tradução usada na UFPE](https://cin.ufpe.br/~can/Arquivos/ch7-9-traduzido-3pp.pdf)
- Outras disciplinas da UFU, UFSCar, UFES, UFSC, UFLA, UNESP e USP

**Limites desta conferência**

- Os livros comerciais mais adotados (Cormen, Szwarcfiter, Celes, Goodrich, Tenenbaum) **não foram consultados diretamente**. Quem tiver um exemplar pode confirmar ou corrigir.
- A contagem é automática: mede a presença das formas, não a preferência de cada autor.
- Parte das ocorrências em inglês vem de nomes no código e de referências.
