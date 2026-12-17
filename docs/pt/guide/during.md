---
title: Durante a call
description: Seu agente lê a transcrição ao vivo e manda a próxima frase para você dizer.
---

# Durante a call

Seu agente lê a transcrição enquanto você fala e manda recados curtos: o que a pessoa acabou de dizer, o que isso significa e a próxima frase.

> Estou numa call com a Ines agora. Acompanhe.

No Claude Code: `/follow-call`.

## Como é um bom recado

> **Ela disse:** "A gente nunca mediu."
>
> **Diga:** "Vamos estimar agora, juntos? Quantas horas foram no mês passado?"

Você lê em três segundos. Vem um recado por vez, e nenhum quando não há o que acrescentar.

## No que ele presta atenção

| Sinal | O que você recebe |
|---|---|
| você explica o produto antes de aparecer uma dor | uma pergunta que devolve a conversa para a pessoa |
| uma dor sem número | uma pergunta só: horas, pessoas ou retrabalho |
| o preço aparece antes de vocês concordarem sobre o problema | um resumo curto e "é disso que vocês precisam?" |
| alguém promete o que não existe | um alerta e a versão honesta da frase |
| "preciso falar com meu sócio" | a oferta de preparar a página que ele vai ver |

A lista completa está em `playbooks/live-call-copilot.md`. Veja os [roteiros](/pt/agents/playbooks).

## Do que você precisa

1. Um gravador que escreva o texto **enquanto** a call acontece. Veja [transcrições](/pt/tool/transcripts).
2. Um agente que rode um comando em segundo plano e reaja às linhas novas. O Claude Code faz isso. Nos outros, peça de novo sempre que quiser uma atualização.

Teste com um arquivo, sem call nenhuma:

```console
$ python3 tools/calls.py --root examples/demo-pt live --source file --name examples/demo-pt/meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md --once --since 0:22
reading file: examples/demo-pt/meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md
[00:22] Ines Duarte: Sim, é isso.
[00:25] Sam Rivera: Quantas horas por mês isso toma hoje?
[00:30] Ines Duarte: A gente nunca mediu. Talvez sessenta.
[00:41] Sam Rivera: Então a gente mede na primeira semana e de novo na sexta. São seis semanas, quatro pessoas, R$ 6.000 no total.
[01:02] Ines Duarte: Fechado. Me manda as semanas e eu escolho as pessoas.
```

Sem `--once`, ele continua lendo. Com o Wispr Flow e o Slaiky, o comando termina sozinho, pouco depois da call. Com um arquivo, quem encerra é você.

## Bom saber

- O texto chega atrasado, de alguns segundos a um minuto. Alguns recados vão chegar tarde demais.
- Os nomes na transcrição ao vivo vêm errados com frequência. O agente se guia pelo conteúdo, e mesmo assim pode errar.
- **Avise que você está gravando.** Em muitos lugares a lei exige, e de todo jeito é o justo.
