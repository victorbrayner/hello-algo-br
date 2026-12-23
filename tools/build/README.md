# Gerador do site

Substitui a ferramenta privada do projeto original. Gera um site de um único idioma, publicado na raiz do domínio.

```sh
pip install -r tools/build/requirements.txt
python tools/build/build.py en --site-url https://exemplo.com/   # gera build/en/
zensical build -f build/en/mkdocs.yml --clean                    # gera build/en/site/
```

Para visualizar: `node tools/build/serve.mjs build/en/site 8765`. Evite o `python -m http.server`, que derruba imagens quando a página faz muitos pedidos ao mesmo tempo.

| Arquivo | Função |
| --- | --- |
| `build.py` | Monta a edição: páginas, tema e `mkdocs.yml` |
| `markdown.py` | Numeração, legendas, abas de código, PythonTutor |
| `codeblocks.py` | Recorta funções e classes dos códigos-fonte |
| `figures.py`, `dark_palette.json` | Variantes `.dark.svg` das figuras |
| `figure_descriptions.py` | Descrições para leitores de tela, lidas dos `*.a11y.json`: um bloco oculto por figura e os textos de cada passo das animações |
| `homepage.py`, `static/home.html` | Página inicial: conteúdo de `overrides/homepage`, layout, cena animada e `hero-assets.js` |
| `serve.mjs` | Servidor de prévia |
| `locales.py` | Textos e frases que variam por idioma |
| `compare.py` | Compara a saída com a branch `docs` do upstream |

## Verificação de links e publicação

```sh
python tools/build/linkcheck.py build/pt-br/site
```

O Netlify gera e publica o site conforme o `netlify.toml`: prévia em cada PR e produção a cada push na `main`. O endereço público vem da variável `URL`, definida pelo próprio Netlify. O workflow `.github/workflows/site.yml` não publica nada; ele repete o build em modo estrito e a verificação de links no GitHub.

## Conferência com o upstream

O gabarito usado foi a branch `docs` (`9a1d12f71`), que corresponde ao commit `964d32b6e` do `main`:

```sh
git clone --depth 1 -b docs https://github.com/krahets/hello-algo.git ../upstream-docs
git archive 964d32b6e --prefix=golden/ | tar -x -C ..
python tools/build/build.py en --source ../golden
python tools/build/compare.py build/en/docs ../upstream-docs/en/docs -v 40
```

Resultado em 22/12/2026: 114 de 119 páginas com Markdown idêntico (ignorando linhas em branco e o formato das capas). Diferenças restantes:

| Página | Diferença | Motivo |
| --- | --- | --- |
| `index.md` | Contém o HTML da página inicial | O upstream guarda esse HTML em `index.html`, ao lado de um `index.md` só com metadados |
| `chapter_graph/graph_operations.md` | Listagem em C | O upstream repete `findNode` e omite `printGraph` |
| `chapter_hashing/hash_map.md` | Listagem em C | O upstream omite o método `get` |
| `chapter_graph/exercises.md` | IDs de âncora nos títulos | Não existem na fonte |
| `chapter_divide_and_conquer/binary_search_recur.md` | Espaços em um comentário em Go | Expansão de tabulação |

As descrições das figuras não existem na branch `docs`; o gabarito delas é o HTML publicado (branch `gh-pages`). Em 22/12/2026, 221 de 222 blocos da edição inglesa tinham o mesmo conteúdo. A exceção é a Figura 8 de `chapter_heap/top_k`, em que o original põe o parágrafo do quadro antes da tabela.

## O que difere do site original

Conferido em 22/12/2026 contra `https://www.hello-algo.com/en/`, em Edge headless (página inicial e um capítulo).

- O original usa fontes próprias (Inter); aqui é a Noto Sans do `mkdocs.yml`.
- As capas continuam em JPEG (o upstream as embrulha em SVG).
- O tema escuro troca o arquivo da figura (`static/figure-theme.js`), sem o carregador próprio do upstream.
- Imagens e vídeos da página inicial são copiados sem conversão, e os vídeos não têm imagem de capa (`poster`).
