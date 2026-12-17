---
title: Sua primeira call
description: Uma call curta, do texto bruto aos arquivos. Quem faz é o seu agente; aqui você vê cada passo.
---

# Sua primeira call

Uma call de um minuto vira alguns arquivos. Seu agente faz tudo isto quando você diz "arquive". Acompanhe uma vez, e você vai saber reconhecer um trabalho bem feito.

Esta página parte de uma base em que você já rodou `init "Alex Kim" --company "Kim Studio"`:

```console
$ python3 tools/calls.py init "Alex Kim" --company "Kim Studio"
...
```

## A call

Ela está em `examples/first-call-pt.txt`. Noor e as bicicletas são ficção.

<<< ../../../examples/first-call-pt.txt{text}

Leia e marque o que você gostaria de saber daqui a um mês. Provavelmente isto: duas horas toda segunda, um sócio que assina, um plano prometido para sexta.

## 1. Abra uma pasta para ela

```console
$ python3 tools/calls.py new meeting 2026-04-07-pedalwick-intro
meetings/2026/2026-04-07-pedalwick-intro/meeting.md
$ python3 tools/calls.py pull 2026-04-07-pedalwick-intro --source file --name examples/first-call-pt.txt
meetings/2026/2026-04-07-pedalwick-intro/transcript.md: 8 lines, until 01:04. First words: Oi, Noor, obrigado por ligar. O que fez você escrever para a gente?
```

O primeiro comando cria o resumo a partir de um arquivo em branco. O segundo salva a conversa, palavra por palavra. Ele só junta falas seguidas da mesma pessoa.

## 2. Escreva o que mudou

```md [meetings/2026/2026-04-07-pedalwick-intro/meeting.md]
---
id: 2026-04-07-pedalwick-intro
date: 2026-04-07
title: "Pedalwick: primeira conversa"
kind: sales
participants: [noor-haddad, alex-kim]
organizations: [pedalwick, kim-studio]
projects: [pedalwick-stock]
language: pt-BR
recorder: none
speaker_labels: reliable
summary: "Noor perde duas horas toda segunda juntando três planilhas. Alex prometeu um plano de uma página até sexta."
---

# Pedalwick: primeira conversa

## Em resumo
O estoque está em três planilhas que nunca batem. Isso custa duas horas por semana e compras erradas.

## Em aberto
- Quanto tempo até as lojas fazerem isso sem Noor? A pergunta foi feita e a gente não respondeu.
```

Quem lê o trecho entre os `---` é a ferramenta. O `summary` diz, em uma linha, o que mudou por causa da call.

## 3. Escreva quem é a pessoa

```yaml [people/noor-haddad.yaml]
id: noor-haddad
name: Noor Haddad
aliases: [Noor]
relation: lead
organizations: [{org: pedalwick, role: "sócio(a)"}]
headline: "Toca a Pedalwick, três lojas de aluguel de bicicletas. Junta as planilhas de estoque à mão."
facts:
  - {type: pain, claim: "Duas horas toda segunda juntando três planilhas que nunca batem.", src: 2026-04-07-pedalwick-intro, confidence: high}
  - {type: decision_power, claim: "Decide, mas Elias, que é sócio, assina o que custa dinheiro.", src: 2026-04-07-pedalwick-intro, confidence: high}
open_questions:
  - "Quanto custaram os capacetes a mais?"
research: {status: none}
updated: 2026-04-07
```

Todo fato leva `src`, a call de onde ele veio. O que ninguém disse virou pergunta.

## 4. Escreva a empresa e o projeto

```yaml [organizations/pedalwick.yaml]
id: pedalwick
name: Pedalwick
relation: lead
headline: "Aluguel de bicicletas, com três lojas."
facts:
  - {type: pain, claim: "Comprou capacete que já tinha, porque as planilhas não batiam.", src: 2026-04-07-pedalwick-intro}
research: {status: none}
updated: 2026-04-07
```

```yaml [projects/pedalwick-stock.yaml]
id: pedalwick-stock
name: Pedalwick, uma lista só de estoque
kind: deal
status: active
stage: "plano prometido"
headline: "Uma lista que as três lojas mantêm, sem Noor ter que juntar planilhas."
organizations: [pedalwick]
people: [noor-haddad, alex-kim]
next_step: "Alex manda o plano de uma página."
updated: 2026-04-07
```

## 5. Escreva quem deve o quê

```yaml [ledger/commitments.yaml]
- {id: c-2026-04-07-1, owner: alex-kim, to: noor-haddad, what: "Mandar um plano de uma página, com o tempo até as lojas fazerem sem ajuda.", due: 2026-04-10, projects: [pedalwick-stock], src: 2026-04-07-pedalwick-intro, status: open}
```

"Até sexta" virou uma data. Ninguém precisa lembrar qual sexta era.

## 6. Confira

```console
$ python3 tools/calls.py index
index.yaml written
$ python3 tools/calls.py check
ok: 1 meetings, 2 people, 2 organizations, 1 projects, 0 decisions, 1 commitments
```

## Agora pergunte

```console
$ python3 tools/calls.py brief pedalwick
# Pedalwick (organization pedalwick, lead)
Aluguel de bicicletas, com três lojas.

## Facts
- pain: Comprou capacete que já tinha, porque as planilhas não batiam. [2026-04-07-pedalwick-intro]

## Projects
- pedalwick-stock (active): Alex manda o plano de uma página.

## Meetings, newest first
- 2026-04-07-pedalwick-intro: Noor perde duas horas toda segunda juntando três planilhas. Alex prometeu um plano de uma página até sexta.

## Owed
- [open] alex-kim: Mandar um plano de uma página, com o tempo até as lojas fazerem sem ajuda. (due 2026-04-10) [2026-04-07-pedalwick-intro]
...
```

## Como saber se ficou bom

- O resumo diz o que **mudou**, não os assuntos da conversa.
- Nenhum fato sem fonte, e nenhuma fonte que não diga aquilo.
- Toda promessa tem quem deve e, quando alguém falou em prazo, uma data.
- As dúvidas estão escritas como perguntas.
