---
title: Pesquise as pessoas
description: Complete o que falta com fontes públicas e profissionais, e anote o que não foi encontrado.
---

# Pesquise as pessoas

De algumas pessoas você só tem uma linha de contexto. Pergunte:

> Sobre quem a gente sabe pouco demais?

```console
$ python3 tools/calls.py --root examples/demo-pt gaps
quillmere-foods (organization, research partial, 1 live projects)
  ? Podemos usar a empresa como caso público depois do projeto?
ines-duarte (person, research partial, 1 live projects)
  ? Qual é o limite que ela aprova sozinha?
mara-lindqvist (person, research none, 0 live projects)
  ? Ela nos apresentaria a duas pessoas que dirigem operações?
```

Quem está em projetos em andamento aparece primeiro. As linhas com `?` são perguntas para a próxima conversa.

## As regras

1. **Só o que é público e profissional.** Site da empresa, imprensa, palestras, perfil profissional público.
2. **Busque pelo nome e pela empresa.** Nunca coloque na busca o seu nome, o seu projeto ou o motivo.
3. **Duas coisas precisam bater.** Nome e empresa, ou nome e cargo. Se só o nome bate, é outra pessoa até prova em contrário.
4. **Guarde o link e a data.** Anote também se a página foi aberta ou só apareceu no resultado da busca.
5. **Anote o que não foi encontrado.** Assim ninguém repete a mesma busca na semana que vem.

```yaml
research:
  status: partial
  checked: 2026-03-02
  not_found: ["palestras ou artigos públicos dela"]
```

## Fora dos limites

Família, saúde, religião, política, endereço de casa, dinheiro de pessoa física, dados vazados, perfis fechados. Nem quando é fácil de achar.

## A melhor fonte

Quase sempre é a própria pessoa. Uma pergunta feita na call vale mais do que uma hora de busca, e mostra interesse.
