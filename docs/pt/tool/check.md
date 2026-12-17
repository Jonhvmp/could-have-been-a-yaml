---
title: O que o check diz
description: Cada mensagem do validador, o que significa e como resolver.
---

# O que o `check` diz

O `check` mostra uma linha por problema, com o arquivo na frente. Quase tudo se resolve em um minuto, e o seu agente pode fazer isso: "rode o check e conserte".

## Arquivos e campos

| Mensagem | Como resolver |
|---|---|
| `template not filled, {placeholders} left` | preencha ou apague o que ainda está entre chaves |
| `missing headline` | o campo é obrigatório. Veja a [lista de campos](/pt/tool/schema) |
| `unknown field phone` | o campo não existe. Tire, ou acrescente ao schema |
| `relation=friend not allowed, use one of …` | escolha um dos valores listados |
| `id differs from the path` | o `id` de dentro precisa ser o nome do arquivo |
| `id is not kebab-case` | letras minúsculas, números e hífens |
| `date differs from the path` | a data de dentro precisa ser a do nome da pasta |

## Ligações entre registros

| Mensagem | Como resolver |
|---|---|
| `unknown person noor-hadad` | o id tem erro de digitação, ou a pessoa ainda não tem arquivo |
| `unknown src 2026-04-07-intro` | nenhuma call tem este id. Copie do nome da pasta |
| `broken link proposal.md` | o resumo aponta para um arquivo que não está lá |
| `owner alex has no record in people/` | corrija o `owner` no `config.yaml` |

## Transcrição

| Mensagem | Como resolver |
|---|---|
| ``transcript.md missing and no `original` saying where it is`` | adicione a transcrição, escreva em `original` onde ela está, ou use `recorder: none` |

## Decisões e pendências

| Mensagem | Como resolver |
|---|---|
| `duplicate id` | duas linhas têm o mesmo id |
| `replaces unknown d-2026-03-03-9` | a decisão antiga não existe |
| `done without evidence` | escreva em `evidence` como você sabe, ou use `unverified` |

## Privacidade

| Mensagem | Como resolver |
|---|---|
| `e-mail found, keep it out of records` | apague. O mesmo vale para telefone e número de documento |

Um número que só parece telefone? Escreva de outro jeito, como por extenso.

## O mapa

| Mensagem | Como resolver |
|---|---|
| ``index.yaml: stale, run `calls.py index` `` | rode o comando. Aparece depois de qualquer mudança |

## Erros que param tudo

`invalid YAML near line 12` quer dizer que não dá para ler o arquivo. Quase sempre é um `:` ou uma aspa no meio de um texto que não está entre aspas. Ponha o texto entre aspas duplas:

```yaml
claim: "Ela disse: agora não."
```
