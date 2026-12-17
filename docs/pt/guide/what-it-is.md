---
title: O que é
description: Uma pasta que lembra das suas calls, para o seu agente de IA responder com base nelas.
---

# O que é

Uma pasta que lembra das suas calls. Seu agente de IA escreve nela depois de cada call e consulta antes da próxima.

A call acaba. O agente transforma a transcrição em alguns arquivos pequenos: quem estava lá, qual é a dor, o que foi decidido, quem deve o quê. Uma semana depois você pergunta "o que a gente deve para a Ines?" e recebe a resposta com a fonte de cada linha.

## O problema que resolve

A transcrição guarda as palavras. Você precisa dos fatos.

- **É longa demais.** Uma hora de conversa dá milhares de palavras. Um agente que relê dez calls perde tempo com "tá me ouvindo?".
- **Erra quem falou.** A transcrição automática troca as pessoas e escreve os nomes errado.
- **Espalha tudo.** A promessa está no arquivo de terça, o preço no do mês passado, e o cargo da pessoa em nenhum dos dois.
- **Fica velha.** O preço muda na terceira call, e a primeira continua com o preço antigo.

## O que muda

| Sem a base | Com a base |
|---|---|
| procurar em dez transcrições | `brief ines` |
| "acho que a gente prometeu um plano" | quem, o quê, até quando e em qual call |
| um preço antigo reaparece | a decisão nova aponta para a que ela trocou |
| o agente chuta | todo fato tem fonte, ou vira pergunta |

## Do que é feita

- **Arquivos simples.** Markdown para o que você lê, YAML para o que você consulta.
- **Uma ferramenta pequena.** O [`calls.py`](/pt/tool/commands) reúne, busca e confere.
- **Regras para o agente.** O `AGENTS.md` e o `PROTOCOL.md` dizem como arquivar, pesquisar e acompanhar uma call.

Sem servidor, sem conta, sem banco de dados. Se você apagar a ferramenta, os arquivos continuam fazendo sentido.

## O que não é

- **Não é um gravador.** Você precisa de algo que entregue o texto, como o Wispr Flow, o Slaiky ou a transcrição do seu aplicativo de vídeo. Veja [transcrições](/pt/tool/transcripts).
- **Não é um CRM.** Não tem funil nem relatório. Se você já usa um CRM, continue com ele.
- **Não é automático.** O agente faz o trabalho quando você pede. O resultado depende dele, e vale a pena você ler.

## Para quem é

Para quem faz muitas calls e já trabalha com um agente que lê arquivos, como o Claude Code ou o Codex: quem tem empresa, presta consultoria, trabalha por conta própria, vende em time pequeno ou faz pesquisa.

A seguir: [comece](/pt/guide/get-started).
