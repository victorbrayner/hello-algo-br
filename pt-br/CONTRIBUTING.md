# Como contribuir com a edição pt-BR

Obrigado por ajudar a traduzir o *Hello Algorithms*. O objetivo é um texto correto, claro e agradável para quem está aprendendo.

## Revisar sem programar

Você não precisa usar Git para ajudar, só de uma conta no GitHub. Leia uma página em <https://helloalgobr.netlify.app> e, ao encontrar um problema, [abra uma issue de revisão](https://github.com/victorbrayner/hello-algo-br/issues/new?template=pt-br-revisao.yml).

- Abra uma issue para cada problema.
- Dúvidas também valem: se um trecho não ficou claro para você, o texto pode melhorar.
- Os termos seguem o [glossário](GLOSSARIO.md). Se discordar de um deles, explique o motivo.

## Fontes

- Traduza a partir do inglês (`en/`) e confira o sentido no chinês (`docs/` e `codes/`). **O chinês é a referência.**
- Se o original parecer errado ou ambíguo, avise no pull request. Não corrija em silêncio na tradução.
- Use os termos do [glossário](GLOSSARIO.md).

## Fluxo de trabalho

1. Escolha um documento e combine com o grupo, para ninguém traduzir o mesmo.
2. Crie uma branch a partir da `main`, por exemplo `docs/pt-br-pilha`.
3. Traduza o documento inteiro.
4. Faça commits com o seu nome e mensagens semânticas, como `docs(pt-br): translate the stack chapter`.
5. Abra um pull request por documento e peça a revisão de outra pessoa.

Ao contribuir, você concorda em licenciar a sua tradução sob [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br).

## Estilo

- Trate o leitor por "você", em tom didático e direto.
- Prefira frases naturais em português à tradução palavra por palavra.
- Nos títulos, use maiúscula só na primeira palavra e em nomes próprios.
- Mantenha um termo em inglês apenas quando for o uso corrente.
- No texto do livro, use aspas curvas (“ ”), como no original.
- Em fórmulas e código, mantenha os números como no original, inclusive o ponto decimal.
- Nos comentários do código, use o infinitivo: "Inicializar a pilha", "Obter o tamanho da fila".
- Nas mensagens impressas, mantenha o nome da variável: "Após desempilhar, stack =".

O [capítulo de pilhas e filas](docs/chapter_stack_and_queue/index.md) foi o piloto da tradução e serve de modelo.

## O que traduzir

Texto, títulos, legendas e textos alternativos de imagens, tabelas, quadros (`???` e `!!!`), exercícios, comentários do código, mensagens impressas pelos programas e exemplos do PythonTutor. As descrições das figuras para leitores de tela (arquivos `.a11y.json`) e o texto dentro das figuras SVG também fazem parte da tradução.

## O que não alterar

- Nomes de arquivos, pastas, classes, funções e variáveis.
- Dados de exemplo, mesmo quando forem textos em chinês.
- Fórmulas, links e caminhos de imagens.
- Os marcadores `[file]{...}`, `@tutor`, `<id>`, os blocos `src` e `snippet` e os rótulos das abas, como `"<1>"`.
- Nos arquivos `.a11y.json`: os nomes das chaves e os valores de `book_path`, `id`, `kind` e `schema_version`.

## Figuras, tabelas e quadros

O site numera figuras e tabelas sozinho.

| No original | Escreva |
| --- | --- |
| `Table <id>` | `Tabela <id>` |
| `??? pythontutor "Visualize execution"` | `??? pythontutor "Visualizar execução"` |
| *the figure below*, *the table below* | "a figura abaixo" ou "a figura a seguir", "a tabela abaixo" |
| *the figure above*, *the table above* | "a figura acima", "a tabela acima" |

Essas expressões, também na forma "na figura abaixo", viram o número da figura ou tabela. Outras formas continuam como texto.

## Código, descrições e figuras

Esses três itens são gerados a partir de listas de frases em `tools/translate/pt-br/`: a mesma frase recebe a mesma tradução nas 13 linguagens. Traduza as frases que faltam na lista, em vez de editar os arquivos um a um. O passo a passo está em [`tools/translate/README.md`](../tools/translate/README.md).

## Antes de abrir o pull request

- Releia só o português.
- Compare de novo com o chinês, conferindo os passos de cada exemplo e as complexidades.
- Execute `python tools/translate/check.py pt-br` e corrija o que ele apontar.
- Na prévia do pull request, confira fórmulas, tabelas, imagens, links, abas de código e o PythonTutor.
- Se você mudou código, execute-o e confirme que a saída só difere no texto traduzido.
