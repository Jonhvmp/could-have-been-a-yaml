---
title: Deixe do seu jeito
description: Mude campos, regras, modelos e idioma sem quebrar nada.
---

# Deixe do seu jeito

É uma pasta de texto. Mude o que precisar.

## O que dá para mudar

| Para mudar | Edite |
|---|---|
| campos e valores aceitos | `schema/records.yaml` |
| a cara de um arquivo novo | `templates/` |
| como o agente arquiva e pesquisa | `PROTOCOL.md` |
| por onde o agente começa | `AGENTS.md` |
| como ele ajuda nas calls | `playbooks/` |
| os atalhos do Claude Code | `.claude/skills/` |

Mude o schema **e** o arquivo de `templates/` juntos. Se ele tiver um campo que o schema não conhece, o `check` reclama.

## Outro idioma

Escreva no seu idioma desde a primeira call. Só os nomes de pastas, de arquivos e as chaves ficam em inglês. Os títulos do resumo também podem ser no seu idioma.

Há uma base preenchida em português:

```console
$ python3 tools/calls.py --root examples/demo-pt open --owner theo-park
LATE c-2026-03-10-1 [open] theo-park: Mandar o plano semana a semana. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
```

## O que dá para apagar

Na sua cópia, isto serve só para aprender e para este site:

- `docs/`, o site que você está lendo;
- `examples/`, as bases fictícias;
- `tests/` e `.github/`, se você não vai mexer na ferramenta.

## Com um time

Ponha a pasta num repositório privado que todo mundo possa abrir.

- Todo mundo lê tudo. Se isso for um problema, faça bases separadas.
- Arquive uma call por mudança. Fica mais fácil de revisar.
- Rode o `check` antes de fazer o merge. A automação em `.github/` já faz isso.
- Duas pessoas arquivaram ao mesmo tempo? O `index.yaml` vai dar conflito. Fique com qualquer um dos lados e rode `index` de novo.

## Receba as novidades

Uma cópia feita com **Use this template** não acompanha este repositório. Quando algo novo interessar, copie o arquivo: quase toda mudança é no `tools/calls.py`, que é um arquivo só. Depois rode o `check`.

## Mais de uma base

Trabalho e voluntariado não precisam morar juntos. Faça duas pastas e escolha com `--root`.
