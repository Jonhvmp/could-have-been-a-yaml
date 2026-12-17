---
title: Algo deu errado
description: O que fazer quando a ferramenta ou o agente não se comporta.
---

# Algo deu errado

## A ferramenta

**`PyYAML is missing`**

```bash
pip install -r requirements.txt
```

Se o seu sistema recusar, use um ambiente separado:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**`already set up for …`**

O `init` só roda uma vez. Para trocar quem é `owner`, edite o `config.yaml`.

**O `brief` responde "which one?"**

O nome serve para mais de um registro. Use um dos ids que ele listou.

**O `brief` responde "not found"**

Busque com o `find`. O nome pode estar errado na transcrição. Se a pessoa já existe, coloque essa forma em `aliases`.

**O `check` mostra uma lista enorme**

Comece pela primeira linha. Um arquivo quebrado pode causar várias mensagens. Cada uma está explicada em [o que o check diz](/pt/tool/check).

## A transcrição ao vivo

**`FAILED to read the transcript`**

- O gravador está ligado, e há uma call acontecendo?
- Com `host`, o comando `ssh seu-atalho echo ok` responde sem pedir senha?
- Com arquivo, o caminho está certo?

**`WARNING: 3 minutes without new lines`**

Ninguém está falando, ou o gravador parou. Dê uma olhada nele: alguns param quando você troca de microfone ou de janela.

**O texto para no meio da call**

O gravador fechou o arquivo. Ligue de novo, ou cole o resto para o seu agente depois.

## O agente

**Ele não segue as regras**

Diga "leia o AGENTS.md e o PROTOCOL.md e faça de novo". Se a conversa já está longa, comece outra.

**Ele criou a mesma pessoa duas vezes**

Diga "Ines e Agnes são a mesma pessoa. Junte as duas." Depois confira `aliases`.

**Ele escreveu algo que ninguém disse**

Pergunte "qual linha da transcrição diz isso?". Se não houver nenhuma, mande tirar o fato e escrever uma pergunta.

**Ele diz que terminou, mas o `check` reclama**

Não terminou. Diga "rode o check até aparecer ok".

## Ainda não resolveu?

[Abra uma issue](https://github.com/Jonhvmp/could-have-been-a-yaml/issues). Escreva o comando, o que ele mostrou e qual é o seu sistema. **Nunca cole as suas calls**: reproduza o problema com `--root examples/demo-pt`.
