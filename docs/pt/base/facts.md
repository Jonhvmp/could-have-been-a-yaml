---
title: Fatos e fontes
description: A regra que mantém a base honesta. Sem fonte, não é fato.
---

# Fatos e fontes

**Sem fonte, não é fato.** É a regra que faz o resto funcionar.

```yaml
- {type: pain, claim: "Só o Paulo sabe conferir as notas dos fornecedores.", src: 2026-03-03-quillmere-foods-discovery, confidence: high}
```

## O que pode ser fonte

| `src` | Quando |
|---|---|
| o id de uma call | foi dito nela |
| o nome de um arquivo em `notes/` | um texto que junta várias calls |
| um link com `https://` | pesquisa pública |
| `owner` | você contou direto ao agente |

Mais de uma fonte? Use uma lista: `src: [2026-03-03-…, 2026-03-10-…]`.

## Quanta certeza a gente tem

| `confidence` | O que significa |
|---|---|
| `high` | a própria pessoa disse, ou foi lido na fonte |
| `medium` | outra pessoa disse, ou a transcrição pode ter trocado quem falou |
| `low` | um palpite, e o texto do fato precisa dizer isso |

O `brief` mostra essa marca nos que não são `high`.

## Números

Escreva quem disse. "Cerca de 60 horas por mês, **estimativa dela**" é diferente de 60 horas medidas.

Um número usado para explicar uma ideia é um exemplo. Na base fictícia, a Mara fala em R$ 10.000 "como exemplo de preço". Isso fica no resumo daquela call, marcado, e nunca vira um termo do projeto.

## Citações

Copie a fala como foi dita, no idioma dela. Se o transcritor errou uma palavra, a correção vai entre colchetes: `"a gente usa o [Claude] todo dia"`.

## Quando você não sabe

Escreva a pergunta.

```yaml
open_questions:
  - "Qual é o limite que ela aprova sozinha?"
```

Uma boa pergunta vale mais do que um fato errado, e já diz o que falar na próxima call.
