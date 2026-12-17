---
title: Projetos
description: Em que pé está cada coisa, e o próximo passo, que é um só.
---

# Projetos

Projeto é tudo o que continua de uma call para outra.

| `kind` | Exemplo |
|---|---|
| `product` | algo que você constrói |
| `deal` | algo que você está tentando vender |
| `engagement` | um trabalho que você está fazendo para um cliente |
| `partnership` | algo que você faz junto com outra empresa |

<<< ../../../examples/demo-pt/projects/quillmere-invoices.yaml

## Status

| `status` | O que significa |
|---|---|
| `active` | tem alguém trabalhando nisso |
| `waiting` | depende de outra pessoa ou de uma data |
| `paused` | parado de propósito |
| `won`, `lost` | como um negócio terminou |
| `superseded` | outro projeto tomou o lugar |

O `stage` diz o mesmo nas suas palavras: "plano prometido", "começa em 23 de março".

## Um próximo passo só

O `next_step` é uma ação, com o nome de quem vai fazer. Se você precisa de uma lista, ela vai para as [pendências](/pt/base/ledger).

## Termos

O `terms` guarda o preço e o escopo que foram **oferecidos de verdade**, cada um com a fonte. Um número que alguém usou como exemplo não entra aqui.
