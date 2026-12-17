---
title: Comece
description: Faça a sua cópia privada, diga quem você é e faça a primeira pergunta.
---

# Comece

Você precisa de duas coisas no computador:

- **Um agente que leia arquivos e rode comandos**, como o [Claude Code](https://code.claude.com/docs) ou o [Codex](https://developers.openai.com/codex). [Como cada um funciona aqui](/pt/agents/).
- **[Python](https://www.python.org/downloads/) 3.9 ou mais novo.** Em alguns computadores o comando é `python`, e não `python3`.

## 1. Faça uma cópia privada

No [GitHub](https://github.com/Jonhvmp/could-have-been-a-yaml), clique em **Use this template**, depois em **Create a new repository**, e escolha **Private**.

::: danger Escolha Private
Sua base vai guardar o que outras pessoas contaram a você. Numa cópia pública, qualquer um lê.
:::

Depois baixe:

```bash
git clone https://github.com/SEU-NOME/SUA-BASE.git
cd SUA-BASE
pip install -r requirements.txt
```

O GitHub pede o seu login, porque a cópia é privada. Se o `pip` recusar, veja [algo deu errado](/pt/help/troubleshooting).

Você também pode pular o GitHub: baixe o ZIP e deixe a pasta só no seu computador.

## 2. Diga quem você é

```console
$ python3 tools/calls.py init "Alex Kim" --company "Kim Studio"
index.yaml written
ready, owner is alex-kim. Next: add how transcribers misspell the name to `aliases` in people/alex-kim.yaml
```

Isso cria o seu registro e o da sua empresa. O seu id, aqui `alex-kim`, serve para ver só o que você deve: `open --owner alex-kim`.

A linha `Next` é opcional. Se o seu gravador escreve o seu nome errado, ponha o jeito errado em `aliases`, e a ferramenta encontra você mesmo assim.

## 3. Veja uma base preenchida

O repositório vem com uma base pequena em que tudo é ficção. Pergunte algo a ela:

```console
$ python3 tools/calls.py --root examples/demo-pt brief ines
# Ines Duarte (person ines-duarte, lead)
Diretora de operações da Quillmere Foods e dona da dor: notas conferidas à mão por uma pessoa só.
...
## Owed
- [open] theo-park: Mandar o plano semana a semana. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
- [open] ines-duarte: Escolher as quatro pessoas que entram. (due 2026-03-18) [2026-03-10-quillmere-foods-plan]
...
```

A ideia toda é esta: você dá um nome e recebe tudo o que importa. Os títulos da ferramenta saem em inglês: `Facts` são os fatos, `Owed` são as pendências.

## 4. Arquive a primeira call

Abra a pasta com o seu agente e diga:

> Aqui está a transcrição da minha call de hoje. Arquive.

Cole o texto ou diga onde está o arquivo. [De onde vem a transcrição](/pt/tool/transcripts). Não tem uma transcrição à mão? Use a nossa: `examples/first-call-pt.txt`.

Quando o agente terminar, este comando precisa mostrar `ok`:

```console
$ python3 tools/calls.py check
ok: 0 meetings, 1 people, 1 organizations, 0 projects, 0 decisions, 0 commitments
```

Depois da primeira call, os seus números serão maiores.

## A seguir

- [Acompanhe uma call do texto aos arquivos](/pt/guide/first-call), passo a passo.
- [Use no dia a dia](/pt/guide/before): antes, durante e depois da call.
- [Mantenha privado o que é privado](/pt/base/privacy).
