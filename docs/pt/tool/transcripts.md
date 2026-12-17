---
title: Transcrições
description: De onde vem o texto, e como ligar o seu gravador.
---

# Transcrições

A base precisa de texto. Ela não grava.

| O seu caso | Faça isto |
|---|---|
| Wispr Flow no Mac | nada, já é o padrão |
| Slaiky no Mac | `source: slaiky` dentro de `live`, no `config.yaml` |
| um aplicativo que escreve um arquivo de texto | `--source file --name caminho` |
| Google Meet, Zoom, Teams | exporte ou copie a transcrição, depois use um arquivo ou cole para o seu agente |
| nada | conte ao agente o que aconteceu e use `recorder: none` |

## Configuração

```yaml [config.yaml]
owner: alex-kim

live:
  source: wispr        # wispr | slaiky | file
  host: local          # ou um atalho de SSH
  every_seconds: 20
```

As opções do comando valem mais do que este arquivo.

## Wispr Flow

Lê os arquivos de reunião em `~/Library/Application Support/Wispr Flow/meetings`. O `live` acompanha o texto conforme ele chega. O `pull` usa a versão melhorada quando o Wispr termina de fazê-la, em geral algum tempo depois da call.

::: warning Atenção
Este é um formato interno do aplicativo, não um formato público. Uma atualização pode mudá-lo. Se parar de funcionar, copie o texto do aplicativo e use um arquivo.
:::

## Slaiky

Lê as transcrições em `~/Documents/Slaiky/Transcripts`.

## Qualquer arquivo de texto

Uma linha por fala. Todas estas funcionam:

```text
[01:02] Ana: oi
[00:01:02] Ana: oi
**[01:02] Ana:** oi
01:02 oi
```

Uma linha sem horário se junta à de cima. As linhas antes do primeiro horário são ignoradas.

```bash
python3 tools/calls.py live --source file --name ~/Desktop/call.txt
python3 tools/calls.py pull 2026-04-07-pedalwick-intro --source file --name ~/Desktop/call.txt
```

## Agente em outro computador

Seu agente roda num servidor, e o gravador no seu notebook? Ponha em `host` um atalho de SSH do notebook:

```text [~/.ssh/config]
Host laptop
  HostName 192.168.0.20
  User alex
```

```yaml [config.yaml]
owner: alex-kim

live:
  source: wispr
  host: laptop
```

Teste: `ssh laptop echo ok` precisa responder sem pedir senha.

## Nomes errados

A transcrição automática troca quem falou e escreve os nomes de ouvido. Por isso:

- use `speaker_labels: unreliable` na call;
- coloque as formas erradas em `aliases`;
- quando importar quem disse, confira no áudio ou pergunte.
