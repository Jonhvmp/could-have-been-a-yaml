---
title: Depois da call
description: Arquive no mesmo dia. São nove passos para o agente e um minuto de leitura para você.
---

# Depois da call

> A call acabou. Arquive.

No Claude Code: `/file-call`.

## O que o agente faz

1. Cria a pasta da call.
2. Salva a transcrição, palavra por palavra.
3. Escreve o resumo: o que foi dito, decidido e prometido, e o que o seu lado disse de errado.
4. Atualiza cada pessoa, só com fatos novos.
5. Atualiza a empresa e o projeto.
6. Registra decisões e pendências.
7. Anota quem falta pesquisar.
8. Roda `index` e `check` até aparecer `ok`.
9. Conta em cinco linhas o que foi decidido, o que você deve e o que ficou em aberto.

As regras estão no `PROTOCOL.md`, seção 2. [Sua primeira call](/pt/guide/first-call) mostra os arquivos.

## O que você faz

Leia as cinco linhas e se pergunte:

- **Falta alguma decisão?** Ou tem uma ideia escrita como se fosse decisão?
- **Todo preço é de verdade?** As pessoas inventam números para explicar uma ideia. Esses precisam estar marcados como exemplo.
- **Tem algo que não deveria estar ali?** Veja [privacidade](/pt/base/privacy).

Para corrigir, é só falar: "o preço era um exemplo, não uma oferta". O agente conserta o registro.

## Quando algo muda

Um fato novo que contradiz um antigo não apaga o antigo. O antigo ganha uma data de fim:

```yaml
facts:
  - {type: role, claim: "Chefia vendas.", src: 2026-02-10-intro, until: 2026-06-01}
  - {type: role, claim: "Cuida de operações.", src: 2026-06-01-catch-up}
```

Uma decisão nova aponta para a que ela encerrou. Assim o preço antigo não volta:

```yaml
- {id: d-2026-03-05-1, date: 2026-03-05, what: "Preço fechado.", replaces: [d-2026-03-03-1], src: 2026-03-05-mentor-pricing, status: holds}
```

## Sem transcrição?

Arquive de memória. Use `recorder: none` e conte ao agente o que aconteceu. É melhor do que nada, e o registro diz de onde veio.

## Um monte de calls antigas

Coloque os arquivos em `inbox/` e diga:

> Arquive tudo o que está na inbox, começando pela call mais antiga.

A ordem importa: as calls mais novas corrigem as anteriores. Promessas antigas que ninguém conferiu ficam como `unverified`, não como `open`.
