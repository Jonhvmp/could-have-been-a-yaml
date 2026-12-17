---
layout: page
sidebar: false
home: true
title: Essa call podia ter sido um YAML
titleTemplate: could-have-been-a-yaml
description: Uma pasta que lembra das suas calls, para o seu agente de IA dizer quem falou o quê, o que foi decidido e quem deve o quê.

call:
  title: ["Essa call podia ter sido um", "YAML."]
  lead: "Seu agente de IA anota cada call em arquivos de texto pequenos. Na próxima, ele já conhece a pessoa."
  start: { text: Comece, link: /pt/guide/get-started }
  template: { text: Use o template no GitHub, link: "https://github.com/Jonhvmp/could-have-been-a-yaml" }
  said: O que as pessoas disseram
  written: O que fica
  note: "Exemplo real do repositório. As pessoas são inventadas."
  again: Ver de novo
  pairs:
    - { at: "00:31", say: "O Paulo confere todas as notas dos fornecedores. Quando ele falta, a gente só espera.", file: people/ines-duarte.yaml, key: pain, claim: "Só o Paulo sabe conferir as notas dos fornecedores." }
    - { at: "00:52", say: "O fechamento atrasou quatro dias.", file: organizations/quillmere-foods.yaml, key: pain, claim: "O fechamento do mês atrasa sempre que o especialista em notas falta." }
    - { at: "01:27", say: "Compramos uma ferramenta no ano passado e o time largou em três semanas.", file: people/ines-duarte.yaml, key: objection, claim: "Já se queimou com uma ferramenta que o time largou em três semanas." }
    - { at: "01:27", say: "volte com um plano, não com uma lista de preços.", file: ledger/commitments.yaml, key: what, claim: "Voltar com um plano, não com uma lista de preços." }

ask:
  title: Pergunte pelo nome
  lead: "Cada resposta mostra de que call ela veio."
  questions: ["Quem é a Ines?", "O que está atrasado?", "O que a gente não sabe?"]

when:
  title: Antes, durante e depois
  steps:
    - { key: antes, link: /pt/guide/before, say: "Falo com a Ines em 20 minutos.", text: "Você recebe o que ela disse, o que deve a ela e o que perguntar." }
    - { key: durante, link: /pt/guide/during, say: "Estou numa call. Acompanhe.", text: "Seu agente lê junto e manda a próxima frase para você dizer." }
    - { key: depois, link: /pt/guide/after, say: "A call acabou. Arquive.", text: "A transcrição vira pessoas, decisões e promessas." }

files:
  title: É só uma pasta
  lead: "Abra qualquer arquivo. É só isso mesmo."

not:
  title: O que ele não faz
  lines:
    - "Não grava. Você precisa da transcrição do seu gravador."
    - "Não trabalha sozinho. Um agente faz quando você pede, e ele pode errar."
    - "Não é público. Sua cópia guarda a fala de outras pessoas, então deixe privada."

start:
  title: Três passos até a primeira call
  steps: ["Faça uma cópia privada do template.", "Diga o seu nome a ele.", "Dê uma transcrição ao seu agente e diga “arquive”."]
  text: Comece
  link: /pt/guide/get-started
  explain: { text: Explique para alguém, link: /pt/guide/explain }

end: "fim do arquivo"
---

<Home />
