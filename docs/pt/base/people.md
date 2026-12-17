---
title: Pessoas e empresas
description: Um arquivo para cada. Fatos curtos, cada um com a fonte, e as perguntas ainda em aberto.
---

# Pessoas e empresas

## Pessoas

<<< ../../../examples/demo-pt/people/ines-duarte.yaml

| Campo | O que escrever |
|---|---|
| `aliases` | apelidos, e como os transcritores erram o nome |
| `relation` | o que a pessoa é para você: `lead`, `client`, `mentor`, `partner` e outros |
| `organizations` | onde trabalha e em que cargo |
| `headline` | uma linha: quem é essa pessoa para você |
| `facts` | o que você sabe, cada coisa com [a fonte](/pt/base/facts) |
| `how_to_talk` | o que funciona com essa pessoa, pela experiência |
| `open_questions` | o que você ainda quer saber |
| `research` | o que foi [pesquisado](/pt/guide/research) e o que não foi encontrado |

### Os aliases ajudam muito

Os transcritores escrevem os nomes de ouvido. Ines vira Agnes. Coloque a forma errada em `aliases` e a ferramenta encontra a Ines do mesmo jeito:

```console
$ python3 tools/calls.py --root examples/demo-pt brief Agnes
# Ines Duarte (person ines-duarte, lead)
...
```

Antes de criar alguém, o agente precisa buscar. A mesma pessoa em dois arquivos é a bagunça mais comum.

### Tipos de fato

`role`, `background`, `goal`, `pain`, `need`, `preference`, `objection`, `decision_power`, `way_of_working`, `ai_use`, `relationship`, `company`, `number`, `event`, `quote`.

Vale preencher primeiro `decision_power` e `objection`.

## Empresas

A mesma ideia, para uma empresa ou comunidade.

<<< ../../../examples/demo-pt/organizations/quillmere-foods.yaml

O que é da empresa fica aqui, e não em cada pessoa. Se três pessoas trabalham lá, o número de funcionários é escrito uma vez só.

## Mantenha curto

Um registro é uma página que você lê antes da call. Quando passa de 120 linhas, o detalhe volta para a call e só o fato fica.
