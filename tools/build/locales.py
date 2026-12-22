"""Per-language strings and phrase rules used while generating the pages."""

LOCALES = {
    "en": {
        "chapter": "Chapter {n}.",
        "figure": "Figure {n}",
        "table": "Table {n}",
        "in_this_chapter": "In this chapter",
        "tutor_title": "Visualize execution",
        "full_screen": "View full screen >",
        # (regex, replacement, direction); {ref} is the figure or table label
        "references": [
            (r"\bThe figure below\b", "{ref}", "figure", 1),
            (r"\bthe figure below\b", "{ref}", "figure", 1),
            (r"\bThe table below\b", "{ref}", "table", 1),
            (r"\bthe table below\b", "{ref}", "table", 1),
            (r"\bThe figure above\b", "{ref}", "figure", -1),
            (r"\bthe figure above\b", "{ref}", "figure", -1),
            (r"\bThe table above\b", "{ref}", "table", -1),
            (r"\bthe table above\b", "{ref}", "table", -1),
        ],
    },
    "pt-br": {
        "chapter": "Capítulo {n}.",
        "figure": "Figura {n}",
        "table": "Tabela {n}",
        "in_this_chapter": "Neste capítulo",
        "tutor_title": "Visualizar execução",
        "full_screen": "Ver em tela cheia >",
        "references": [
            (r"\bA figura (a seguir|abaixo)\b", "A {ref}", "figure", 1),
            (r"\ba figura (a seguir|abaixo)\b", "a {ref}", "figure", 1),
            (r"\bNa figura (a seguir|abaixo)\b", "Na {ref}", "figure", 1),
            (r"\bna figura (a seguir|abaixo)\b", "na {ref}", "figure", 1),
            (r"\bA tabela (a seguir|abaixo)\b", "A {ref}", "table", 1),
            (r"\ba tabela (a seguir|abaixo)\b", "a {ref}", "table", 1),
            (r"\bNa tabela (a seguir|abaixo)\b", "Na {ref}", "table", 1),
            (r"\bna tabela (a seguir|abaixo)\b", "na {ref}", "table", 1),
        ],
    },
}

# Pages not translated yet keep their English phrases; number those references too
LOCALES["pt-br"]["references"] += LOCALES["en"]["references"]
