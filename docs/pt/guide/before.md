---
title: Antes da call
description: Entre sabendo o que a pessoa disse, o que você deve a ela e o que perguntar.
---

# Antes da call

Diga ao seu agente:

> Falo com a Ines em 20 minutos. Me prepare.

No Claude Code você também pode digitar `/prepare-call`.

## O que você deve receber

1. **Quem vai estar lá** e o que cada pessoa decide.
2. **O que está pendente**, dos dois lados.
3. **O fato que muda a conversa.** Algo que a pessoa disse, um prazo que você perdeu, alguém que vocês conhecem em comum.
4. **O que dizer:** uma frase para abrir, três perguntas, uma frase para fechar.
5. **O que não dizer:** promessas que você não pode cumprir, números que não pode provar.

## Faça você mesmo

```console
$ python3 tools/calls.py --root examples/demo-pt brief ines
...
## How to talk
- Comece pelo fechamento das notas, não pela ferramenta.
- Ela responde com exemplos. Pergunte quando foi a última vez.

## Open questions
- Qual é o limite que ela aprova sozinha?
...
```

Dá para pedir vários nomes de uma vez: a pessoa, a empresa e o projeto.

```bash
python3 tools/calls.py brief ines quillmere-foods quillmere-invoices
```

Nome escrito errado também funciona, se esse erro estiver em `aliases`.

## Ainda não tem nada sobre a pessoa?

O agente deve avisar e [pesquisar a pessoa](/pt/guide/research) em fontes públicas e profissionais. Se faltam dois minutos para a call, o site da empresa basta.

## Comece a semana

```console
$ python3 tools/calls.py --root examples/demo-pt open
LATE c-2026-03-10-1 [open] theo-park: Mandar o plano semana a semana. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
LATE c-2026-03-10-2 [open] ines-duarte: Escolher as quatro pessoas que entram. (due 2026-03-18) [2026-03-10-quillmere-foods-plan]
c-2026-03-05-1 [open] sam-rivera: Contar como foi a nova abertura. [2026-03-05-mentor-pricing]
```

`LATE` quer dizer que o prazo já passou. Use `--owner seu-id` para ver só o que você deve.
