---
title: Calls
description: Uma pasta por call. O resumo diz o que mudou, a transcrição guarda as palavras.
---

# Calls

```
meetings/2026/2026-03-10-quillmere-foods-plan/
├── meeting.md       o que mudou
└── transcript.md    as palavras
```

Você pode pôr outros arquivos na pasta, como uma proposta ou anotações.

## O resumo

<<< ../../../examples/demo-pt/meetings/2026/2026-03-10-quillmere-foods-plan/meeting.md

### A parte de cima

| Campo | O que escrever |
|---|---|
| `kind` | `sales`, `client`, `partner`, `mentor`, `internal`, `community` ou `vendor` |
| `participants` | quem estava lá |
| `mentioned` | quem só foi citado, se tiver registro |
| `follows` | a call anterior que esta continua |
| `recorder` | de onde veio o texto, ou `none` |
| `speaker_labels` | `reliable`, `unreliable` ou `none` |
| `original` | onde está a transcrição, quando ela não está na pasta |
| `summary` | uma linha: o que mudou por causa desta call |

Todos os campos estão na [lista de campos](/pt/tool/schema).

### O texto

Os títulos podem ser no seu idioma. Mantenha a ordem:

1. Em resumo
2. O que cada pessoa disse
3. Decisões
4. O que o nosso lado disse: preço, promessa, prazo
5. Correções
6. Em aberto

**Correções** é a parte que todo mundo pula e depois faz falta. É ali que você escreve "dissemos semana que vem, e não era possível".

## A transcrição

Fica como chegou. Uma linha por fala:

```text
[00:22] Ines Duarte: Sim, é isso.
[00:25] Sam Rivera: Quantas horas por mês isso toma hoje?
```

O agente nunca lê o arquivo inteiro. Ele procura uma linha quando precisa das palavras exatas:

```console
$ python3 tools/calls.py --root examples/demo-pt find sessenta --transcripts
meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md:8: [00:30] Ines Duarte: A gente nunca mediu. Talvez sessenta.
...
```

## O resumo é história

Corrija os erros dele, mas não acrescente o que aconteceu depois. O que vale **hoje** fica nas pessoas, nos projetos e no `ledger/`.
