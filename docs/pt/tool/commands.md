---
title: Comandos
description: Tudo o que o calls.py faz, com saídas de verdade.
---

# Comandos

Um arquivo só, `tools/calls.py`. Precisa do Python 3.9 ou mais novo e do PyYAML.

```bash
python3 tools/calls.py <comando>
```

Depois do primeiro dia, você quase nunca vai digitar isto. Quem digita é o seu agente. Os exemplos abaixo rodam na base fictícia, com `--root examples/demo-pt`.

| Para | Use |
|---|---|
| preparar uma base nova | [`init`](#init) |
| saber sobre alguém | [`brief`](#brief) |
| buscar | [`find`](#find) |
| ver as pendências | [`open`](#open) |
| ver o que falta saber | [`gaps`](#gaps) |
| começar um arquivo | [`new`](#new) |
| acompanhar uma call | [`live`](#live) |
| salvar uma transcrição | [`pull`](#pull) |
| refazer o mapa | [`index`](#index) |
| validar | [`check`](#check) |

## brief

Tudo o que importa sobre uma pessoa, uma empresa ou um projeto. Aceita id, nome, parte do nome e aliases.

```console
$ python3 tools/calls.py --root examples/demo-pt brief quillmere-invoices
# Quillmere Foods, conferência de notas (project quillmere-invoices, engagement, active)
Seis semanas para quatro pessoas conferirem as notas sem depender de uma.
stage: aprovado na call de 10/03/2026; começa em 23/03/2026
next_step: Theo manda o plano semana a semana; Ines escolhe as quatro pessoas.
org: quillmere-foods. Distribuidora de alimentos com 80 pessoas. Primeira cliente do projeto de notas.

## Terms
- number: R$ 6.000 no total, preço fechado, seis semanas, quatro pessoas. [2026-03-10-quillmere-foods-plan]
...
```

| Opção | O que faz |
|---|---|
| `--limit 8` | quantas calls e decisões mostrar |

Se o nome servir para mais de um registro, ele lista os ids, e você roda de novo com um deles. Se não servir para nenhum, ele avisa. Os dois casos terminam com erro.

## open

Promessas ainda não cumpridas, com as atrasadas marcadas.

```bash
python3 tools/calls.py open
```

| Opção | O que faz |
|---|---|
| `--owner theo-park` | só o que essa pessoa deve |
| `--all` | inclui as antigas que ninguém conferiu |

## find

Procura linhas que tenham **todas** as palavras. Ignora acentos e maiúsculas.

```console
$ python3 tools/calls.py --root examples/demo-pt find horas preço
meetings/2026/2026-03-10-quillmere-foods-plan/meeting.md:16: summary: "Ines confirma o problema e as horas, ouve o preço depois disso e aprova seis semanas."
...
```

| Opção | O que faz |
|---|---|
| `--transcripts` | procura também dentro das transcrições |
| `--limit 30` | para depois dessa quantidade de linhas |

## gaps

Quem falta pesquisar, e as perguntas em aberto. Quem está em projetos em andamento aparece primeiro. Veja [pesquise as pessoas](/pt/guide/research).

```bash
python3 tools/calls.py gaps
```

## init

Rode uma vez, numa base nova.

```bash
python3 tools/calls.py init "Seu Nome" --company "Sua Empresa"
```

Cria o seu registro e o da sua empresa, e preenche `owner` no `config.yaml`. O `--company` é opcional.

## new

Cria um arquivo a partir do modelo.

```bash
python3 tools/calls.py new meeting 2026-04-07-pedalwick-intro
python3 tools/calls.py new person noor-haddad
python3 tools/calls.py new organization pedalwick
python3 tools/calls.py new project pedalwick-stock
```

Nunca escreve por cima de um arquivo. O novo vem com espaços `{assim}` para preencher, e o `check` reclama enquanto sobrar algum.

## live

Mostra a transcrição da call que está acontecendo, linha por linha, até ela acabar.

```bash
python3 tools/calls.py live
```

| Opção | O que faz |
|---|---|
| `--source wispr` | de onde ler: `wispr`, `slaiky` ou `file` |
| `--name` | a gravação, ou o caminho quando a origem é `file`. Padrão: a mais recente |
| `--host` | `local`, ou o atalho de SSH do computador que grava |
| `--since 12:30` | pula o que veio antes |
| `--every 20` | segundos entre uma leitura e outra |
| `--once` | lê uma vez e para |

Mostra `END_OF_CALL` quando o gravador termina, e um `WARNING` depois de três minutos sem linhas novas. Com `--source file` ele não tem como saber que a call acabou: pare você.

Mais em [transcrições](/pt/tool/transcripts).

## pull

Salva uma transcrição pronta na pasta de uma call. Crie a call antes, com `new meeting`.

```bash
python3 tools/calls.py pull 2026-04-07-pedalwick-intro
```

Aceita `--source`, `--name` e `--host`, como o `live`. Não troca uma transcrição que já existe, a não ser que você use `--force`.

## index

Refaz o `index.yaml`, o mapa que o agente lê para encontrar as coisas. Rode depois de qualquer mudança.

```bash
python3 tools/calls.py index
```

## check

Valida tudo e lista o que está errado.

```console
$ python3 tools/calls.py --root examples/demo-pt check
ok: 3 meetings, 4 people, 2 organizations, 1 projects, 3 decisions, 4 commitments
```

Termina com erro quando algo está errado, então dá para usar numa automação. Cada mensagem está explicada em [o que o check diz](/pt/tool/check).

## --root

Usa outra base. Vem **antes** do comando:

```bash
python3 tools/calls.py --root ~/outra-base open
```
