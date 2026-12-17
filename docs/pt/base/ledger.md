---
title: Decisões e pendências
description: Duas listas para todas as calls. O que vale hoje, e quem deve o quê.
---

# Decisões e pendências

Dois arquivos juntam o que estava espalhado por muitas calls. Eles ficam em `ledger/`, que em inglês é um livro de registros.

## Decisões

<<< ../../../examples/demo-pt/ledger/decisions.yaml

| `status` | O que significa |
|---|---|
| `holds` | vale hoje |
| `replaced` | uma decisão mais nova encerrou esta |
| `proposed` | alguém sugeriu, e ainda não está fechado |

O `replaces` aponta para a decisão que acabou. No exemplo, o preço por mês durou dois dias. O `brief` só mostra as que valem, então o preço antigo não volta por acidente.

**Ideia não é decisão.** Se ninguém disse "vamos fazer", é `proposed` ou fica no resumo.

## Pendências

<<< ../../../examples/demo-pt/ledger/commitments.yaml

| `status` | O que significa |
|---|---|
| `open` | ainda falta cumprir |
| `done` | entregue, com `evidence` |
| `dropped` | ninguém quer mais |
| `unverified` | antiga, e ninguém conferiu o que aconteceu |

- `owner` é quem deve. Pode ser mais de uma pessoa: `[sam-rivera, theo-park]`.
- `to` é quem está esperando.
- `due` só entra quando alguém falou uma data.

**`done` precisa de `evidence`.** Sem isso a ferramenta recusa. "Acho que a gente mandou" é `unverified`.

## Veja o que está em aberto

```console
$ python3 tools/calls.py --root examples/demo-pt open --owner theo-park
LATE c-2026-03-10-1 [open] theo-park: Mandar o plano semana a semana. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
```

Use `--all` para incluir as `unverified`.
