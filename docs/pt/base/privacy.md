---
title: Privacidade
description: A base guarda a fala de outras pessoas. O que manter, o que deixar de fora e onde guardar.
---

# Privacidade

Sua base guarda o que outras pessoas contaram a você em confiança. Trate assim.

## Deixe privada

- Sua cópia no GitHub precisa ser **privada**. Confira em **Settings → General**.
- Ou nem use o GitHub. A pasta funciona no seu disco.
- Pense antes de dividir com o time. Quem tem a pasta lê todas as calls.

## O que fica fora dos registros

Nunca em `people/`, `organizations/`, `projects/` ou `ledger/`:

- telefone, e-mail pessoal, endereço de casa;
- documentos e números de documento;
- saúde, família, religião, política;
- senhas e texto de contrato.

O `check` procura formatos comuns de e-mail, telefone e número de documento, e recusa o registro:

```text
people/ines-duarte.yaml: e-mail found, keep it out of records
```

::: warning O que ele não vê
O `check` conhece formatos, não o sentido. Ele não percebe um "o filho dela está doente". E não lê as transcrições nem os resumos.
:::

## Transcrições

Elas guardam tudo, até o que as pessoas disseram sem querer. Você pode:

- **Ficar com o resumo e apagar a transcrição.** No `meeting.md`, escreva em `original` onde ela estava ou por que não existe mais.
- **Cortar um trecho.** Deixe uma marca, como `[12:40] (pessoal, removido)`.

## Seu agente

Os arquivos ficam no seu disco. O que o agente **lê** vai para a empresa que roda o modelo, como qualquer arquivo que você abre com ele. Confira os termos dela, e o que você combinou com os seus clientes, antes de arquivar calls delicadas.

## Gravação

Avise as pessoas de que você está gravando. Em muitos lugares você precisa do consentimento delas. O gravador é seu, e a responsabilidade também.

## Quando alguém pede para ser esquecido

1. Apague o arquivo da pessoa em `people/`.
2. Rode `python3 tools/calls.py check`. Ele lista cada lugar que ainda aponta para ela.
3. Tire o nome desses lugares, dos resumos e das transcrições: `python3 tools/calls.py find "nome da pessoa" --transcripts`.
4. Se você usa Git, o histórico ainda tem os arquivos antigos. Limpe também, ou comece um repositório novo.
