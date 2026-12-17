# could-have-been-a-yaml

**Essa call podia ter sido um YAML. Agora é.**

Uma estrutura de pastas para o seu agente de IA lembrar de todas as suas calls: quem são as pessoas, o que elas contaram, o que foi decidido e quem deve o quê. Só Markdown e YAML, uma ferramenta pequena em Python e nenhum servidor.

**[Leia a documentação](https://jonhvmp.github.io/could-have-been-a-yaml/pt/)** · [In English](README.md)

> **Deixe a sua cópia privada.** Uma base preenchida guarda a fala de outras pessoas. Clique em **Use this template → Create a new repository → Private**, ou deixe só no seu computador.

## O que muda

Você pergunta ao agente "quem é a Ines e o que devemos a ela?", e ele roda um comando em vez de reler transcrições:

```bash
python3 tools/calls.py --root examples/demo brief ines
```

- **Antes da call:** um resumo curto de cada pessoa e empresa, com as promessas em aberto e o que perguntar.
- **Durante:** o agente acompanha a transcrição ao vivo e manda a próxima frase para você dizer.
- **Depois:** a call vira resumo, perfis atualizados, decisões e pendências.

As pessoas e empresas de `examples/demo` são inventadas.

## Comece

Você precisa do Python 3.9 ou mais novo e de um agente que leia arquivos e rode comandos, como o Claude Code ou o Codex.

```bash
pip install -r requirements.txt
python3 tools/calls.py init "Seu Nome" --company "Sua Empresa"
```

Abra a pasta com o seu agente e diga:

> Aqui está a transcrição da minha call de hoje. Arquive.

O `AGENTS.md` explica o resto ao agente. No Claude Code também há três skills: `/prepare-call`, `/follow-call` e `/file-call`.

## Estrutura

| Caminho | O que guarda |
|---|---|
| `AGENTS.md` | por onde todo agente começa |
| `PROTOCOL.md` | como arquivar uma call, acompanhar ao vivo, pesquisar pessoas e o que vale como verdade |
| `meetings/` | uma pasta por call: resumo e transcrição |
| `people/`, `organizations/`, `projects/` | um arquivo YAML para cada, todo fato com a fonte |
| `ledger/` | decisões e pendências de todas as calls |
| `playbooks/` | como ajudar numa call ao vivo e como abrir uma venda pela dor do cliente |
| `schema/records.yaml` | campos e valores aceitos |
| `index.yaml` | mapa gerado de tudo |
| `examples/demo/` | uma base preenchida, toda fictícia |

Nomes de arquivos e chaves ficam em inglês. O que as pessoas disseram fica no idioma delas.

## Comandos

| `python3 tools/calls.py …` | Faz |
|---|---|
| `brief <nome>` | tudo o que importa sobre uma pessoa, empresa ou projeto |
| `open [--owner id]` | pendências em aberto |
| `find <palavras> [--transcripts]` | busca |
| `gaps` | quem falta pesquisar e o que perguntar |
| `new meeting\|person\|organization\|project <id>` | começa um registro |
| `live` | acompanha a transcrição da call que está acontecendo |
| `pull <id da call>` | salva uma transcrição pronta |
| `index`, `check` | refaz o mapa e valida tudo |

## Transcrições

O `live` e o `pull` leem o Wispr Flow e o Slaiky no Mac, ou qualquer arquivo de texto com linhas como `[01:02] Ana: oi` (`--source file --name caminho`). O formato do Wispr é interno do aplicativo e pode mudar.

Seu agente roda em outra máquina? Em `config.yaml`, ponha em `host` o atalho de SSH do computador que grava.

## Limites

- O `check` pega formatos comuns de e-mail, telefone e documento nos registros. Ele não lê as transcrições nem substitui o seu cuidado.
- Transcrição automática troca quem falou. O protocolo manda o agente ler pelo conteúdo, e mesmo assim ele pode errar.
- Os roteiros vêm de fontes públicas e de poucas calls reais. Ninguém mediu o efeito num teste controlado.
- Avise as pessoas quando gravar e siga a lei de consentimento do lugar onde vocês estão.

## Licença

[MIT](LICENSE)
