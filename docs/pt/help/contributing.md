---
title: Contribua
description: Corrija uma palavra, ligue um gravador novo, acrescente um idioma.
---

# Contribua

O projeto é aberto: [github.com/Jonhvmp/could-have-been-a-yaml](https://github.com/Jonhvmp/could-have-been-a-yaml).

## Boas primeiras contribuições

- **Outro gravador.** Leia o texto dele na função `fetch`, dentro de `tools/calls.py`, e acrescente um teste.
- **Windows.** Ninguém testou. Conte o que acontece.
- **Outro idioma** para estas páginas.
- **Uma frase confusa.** Se você precisou ler duas vezes, é defeito.

## Nunca mande calls reais

Use ficção nos exemplos, nos testes e nas issues. Invente a empresa também: pesquise o nome antes, para não usar o de uma que existe.

## Rode no seu computador

```bash
git clone https://github.com/Jonhvmp/could-have-been-a-yaml.git
cd could-have-been-a-yaml
pip install -r requirements.txt
python3 -m unittest discover -s tests
```

Para este site, você também precisa do Node.js 20 ou mais novo:

```bash
cd docs
npm install
npm run dev
```

## Como estas páginas são conferidas

Os testes rodam os exemplos destas páginas e comparam a saída. Se você mudar a ferramenta e uma página passar a mostrar outra coisa, o teste falha e diz onde.

- Blocos marcados como `console` rodam. Uma linha com `...` aceita qualquer coisa.
- Blocos marcados como `bash` não rodam. Use para o que depende do computador de quem lê.
- Inglês e português precisam ter as mesmas páginas e as mesmas seções.

## O que a gente tenta manter

- Um arquivo só para a ferramenta, com o PyYAML como única dependência.
- Palavras simples.
- Nada que mande dados para algum lugar.
