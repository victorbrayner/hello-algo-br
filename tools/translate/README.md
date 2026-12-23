# Ferramentas de tradução

O texto das páginas é traduzido à mão. Código, descrições das figuras e figuras são gerados a partir de `en/` e de listas de frases em `tools/translate/<edição>/`. Não é preciso editar esses arquivos um a um.

| Arquivo | Função | Lista de frases |
| --- | --- | --- |
| `code.py` | Comentários e mensagens do código, dos trechos (`snippets`) e dos links do PythonTutor | `pt-br/code.json` |
| `descriptions.py` | Descrições das figuras para leitores de tela (`.a11y.json`) | `pt-br/descriptions/<capítulo>.json` |
| `figures.py` | Texto dentro das figuras SVG | `pt-br/figures.json` |
| `check.py` | Verificação do capítulo; também roda no CI | |
| `codetext.py` | Separa comentários e textos do código; usado pelos outros | |

## Como traduzir um capítulo

```sh
python tools/translate/code.py pt-br chapter_heap                  # lista as frases que faltam
python tools/translate/descriptions.py pt-br chapter_heap --list
pip install fonttools
python tools/translate/figures.py pt-br chapter_heap --list
```

1. Traduza as páginas em `pt-br/docs/<capítulo>/`.
2. Acrescente às listas as frases que faltam. Frases que já existem são reaproveitadas.
3. Execute os três comandos de novo, sem `--list`, para gravar os arquivos.
4. Execute `python tools/translate/check.py pt-br` e corrija o que ele apontar.
5. Gere o site e olhe todas as figuras (ver [`tools/build`](../build/README.md)).

## Figuras

Nas figuras, cada palavra tem posição fixa e só as letras usadas ficam embutidas. O `figures.py` escreve a tradução no estilo original, alarga a caixa em volta, procura um lado livre e embute as letras acentuadas. Ele avisa quando um rótulo sai da figura ou encosta em outra forma. **Sem avisos ainda não é garantia: olhe o resultado.**

Em `figures.json`:

- `\n` separa as linhas. Para quebrar um texto longo, use mais linhas que o original.
- Código e palavras em destaque vão entre crases: `` "Adicionar o nó `{n}`" ``.
- `{n}` vale para qualquer número: `"Step {n}"` cobre todas as etapas.
- Para ajustar um caso, use `{"text": "...", "anchor": "left", "scale": 0.9, "dx": 10}`. Em `files`, o ajuste vale só para uma figura.

As fontes (Inter e JetBrains Mono, licença SIL OFL) são baixadas na primeira execução para `.fonts/`, que não vai para o Git. São as mesmas versões usadas nas figuras originais.

## O que o `check.py` verifica

- Páginas: mesmos títulos, listas, tabelas, abas, blocos, imagens, links, fórmulas e trechos de código do original.
- Código: idêntico ao inglês fora de comentários e mensagens.
- Descrições: mesma estrutura, mesmos números e chamadas.
- Sobras de inglês e formas da coluna "Não usar" do glossário.

Ele não avalia sentido nem fluidez: isso depende da revisão. Um capítulo só é verificado depois que o seu `index.md` é traduzido.
