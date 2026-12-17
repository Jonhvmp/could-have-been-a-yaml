---
title: Explique para alguém
description: Uma frase, um minuto, cinco minutos. Pronto para falar.
---

# Explique para alguém

Textos para você usar do jeito que estão.

## Em uma frase

> É uma pasta onde meu agente de IA anota cada call, para saber quem é cada pessoa, o que a gente decidiu e quem deve o quê.

## Em um minuto

> Sabe a piada da reunião que podia ter sido um e-mail? Aqui cada call vira uns arquivos de texto pequenos.
>
> Quando a call acaba, meu agente lê a transcrição e escreve quem estava lá, qual é a dor, o que a gente decidiu e o que prometeu. Cada linha diz de qual call veio.
>
> Antes da próxima call, eu digito um nome e recebo tudo numa página só. E durante a call ele pode ir lendo junto e sugerir o que dizer.
>
> É só texto numa pasta. Sem servidor e sem assinatura.

## Em cinco minutos, na tela

Compartilhe o terminal e use a base fictícia. Nada privado aparece.

1. **Mostre a bagunça.** Abra `examples/demo-pt/meetings/2026/2026-03-03-quillmere-foods-discovery/transcript.md`. "Isto é o que sobra de uma call."
2. **Pergunte por uma pessoa.**
   ```bash
   python3 tools/calls.py --root examples/demo-pt brief ines
   ```
   "Digitei quatro letras. Olha o fim de cada linha: é a call de onde aquilo veio."
3. **Pergunte o que está atrasado.**
   ```bash
   python3 tools/calls.py --root examples/demo-pt open
   ```
   "Ninguém precisou lembrar disso."
4. **Mostre um arquivo.** Abra `examples/demo-pt/people/ines-duarte.yaml`. "É texto. Leio sem precisar de aplicativo nenhum."
5. **Arquive uma call ao vivo.** Dê `examples/first-call-pt.txt` ao seu agente e diga "arquive".

## O que as pessoas perguntam

**"Isso grava as minhas calls?"** Não. Usa o texto que o seu gravador já faz.

**"Para onde vão os meus dados?"** Os arquivos ficam onde você colocar. O que o seu agente lê vai para a empresa que faz o agente, como qualquer arquivo que você abre com ele.

**"Isso não é um CRM?"** O CRM acompanha negócios. Isto aqui lembra de pessoas e promessas, e um agente consegue ler tudo.

**"E se o agente errar?"** Acontece. Por isso cada fato tem uma fonte, e a ferramenta recusa fato sem fonte. Você lê e corrige.

**"Preciso saber programar?"** Não, mas precisa de um agente como o Claude Code ou o Codex e do Python no computador.
