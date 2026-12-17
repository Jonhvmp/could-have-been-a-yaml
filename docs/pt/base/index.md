---
title: Como a base é organizada
description: Cinco tipos de registro, uma pasta para cada um, ligados pelo nome.
---

# Como a base é organizada

São cinco tipos de registro. Cada um tem a sua pasta e a sua função.

<Tree />

| Pasta | O que guarda | O que responde |
|---|---|---|
| [`meetings/`](/pt/base/meetings) | uma pasta por call: resumo e transcrição | o que aconteceu |
| [`people/`](/pt/base/people) | um arquivo por pessoa | quem é |
| [`organizations/`](/pt/base/people#empresas) | um arquivo por empresa ou comunidade | o que é |
| [`projects/`](/pt/base/projects) | um arquivo por produto, negócio, trabalho ou parceria | em que pé está |
| [`ledger/`](/pt/base/ledger) | decisões e pendências de todas as calls | o que vale, o que falta cumprir |

E em volta deles:

| Caminho | O que guarda |
|---|---|
| `AGENTS.md` | por onde todo agente começa |
| `PROTOCOL.md` | as regras para escrever |
| `index.yaml` | um mapa gerado de tudo. Nunca edite |
| `notes/` | textos que juntam várias calls |
| `playbooks/` | como ajudar numa call |
| `schema/records.yaml` | campos e valores que a ferramenta aceita |
| `templates/` | os arquivos vazios que o `new` copia |
| `inbox/` | material bruto esperando ser arquivado |
| `archive/` | registros que você aposentou |

## Como um registro aponta para outro

Pelo `id`. A call lista quem estava lá, a pessoa indica a empresa, o projeto lista as pessoas, a promessa diz quem deve. A ferramenta segue esses nomes e monta a página.

```yaml
participants: [ines-duarte, sam-rivera]   # arquivos em people/
organizations: [quillmere-foods]          # arquivo em organizations/
projects: [quillmere-invoices]            # arquivo em projects/
```

Um nome que não leva a nada é erro, e o `check` avisa.

## Nomes

- **Calls:** data e assunto, `2026-03-10-quillmere-foods-plan`.
- **Todo o resto:** palavras minúsculas com hífen, `ines-duarte`.
- **Um id nunca muda.** Se a empresa trocar de nome, o nome novo vai para `aliases`.

## Por que Markdown e YAML

Markdown para o que você lê de cima a baixo, como o resumo de uma call. YAML para o que você consulta, como o cargo de uma pessoa. Os dois abrem em qualquer editor e deixam claro no Git o que mudou.

## Por que nomes em inglês

Pastas, arquivos e chaves ficam em inglês, para qualquer agente e qualquer colega encontrar. **O que as pessoas disseram fica no idioma delas.** Há uma base em português em `examples/demo-pt`, com a mesma estrutura.
