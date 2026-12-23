"""Per-language strings and phrase rules used while generating the pages."""

LOCALES = {
    "en": {
        "chapter": "Chapter {n}.",
        "figure": "Figure {n}",
        "table": "Table {n}",
        "in_this_chapter": "In this chapter",
        "tutor_title": "Visualize execution",
        "full_screen": "View full screen >",
        "description_of": "Description of {figure}: {title}",
        "introduces_table": r"\bThe (three )?tables? (below|adds|lists)\b|\bbelow\.$",
        "overview_title": "{title}: Overview",
        "steps_title": "{title}: Operations",
        "step_label": "Step {n}: {title}",
        "step_prefix": r"^Step \d+\s*[:.]\s*",
        "step_alt": "{figure}, step {n} of {total}: {title}",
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
        "description_of": "Descrição da {figure}: {title}",
        "introduces_table": r"\b[Tt]abelas? (abaixo|a seguir)\b|\babaixo\.$",
        "overview_title": "{title}: visão geral",
        "steps_title": "{title}: operações",
        "step_label": "Etapa {n}: {title}",
        "step_prefix": r"^(?:Etapa|Passo|Step) \d+\s*[:.]\s*",
        "step_alt": "{figure}, etapa {n} de {total}: {title}",
        "references": [
            (r"\bA figura (a seguir|abaixo)\b", "A {ref}", "figure", 1),
            (r"\ba figura (a seguir|abaixo)\b", "a {ref}", "figure", 1),
            (r"\bNa figura (a seguir|abaixo)\b", "Na {ref}", "figure", 1),
            (r"\bna figura (a seguir|abaixo)\b", "na {ref}", "figure", 1),
            (r"\bA tabela (a seguir|abaixo)\b", "A {ref}", "table", 1),
            (r"\ba tabela (a seguir|abaixo)\b", "a {ref}", "table", 1),
            (r"\bNa tabela (a seguir|abaixo)\b", "Na {ref}", "table", 1),
            (r"\bna tabela (a seguir|abaixo)\b", "na {ref}", "table", 1),
            (r"\bA figura acima\b", "A {ref}", "figure", -1),
            (r"\ba figura acima\b", "a {ref}", "figure", -1),
            (r"\bNa figura acima\b", "Na {ref}", "figure", -1),
            (r"\bna figura acima\b", "na {ref}", "figure", -1),
            (r"\bA tabela acima\b", "A {ref}", "table", -1),
            (r"\ba tabela acima\b", "a {ref}", "table", -1),
            (r"\bNa tabela acima\b", "Na {ref}", "table", -1),
            (r"\bna tabela acima\b", "na {ref}", "table", -1),
        ],
    },
}

# Pages not translated yet keep their English phrases; number those references too
LOCALES["pt-br"]["references"] += LOCALES["en"]["references"]
LOCALES["pt-br"]["introduces_table"] += "|" + LOCALES["en"]["introduces_table"]
