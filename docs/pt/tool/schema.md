---
title: Lista de campos
description: Todos os campos e todos os valores aceitos. Montada a partir do arquivo que a própria ferramenta lê.
---

# Lista de campos

Esta página é montada a partir do `schema/records.yaml`, o mesmo arquivo que o `check` lê. Se os dois não baterem, é porque a página ainda não foi atualizada.

<Schema />

## Mude o schema

O schema é seu. Para aceitar um tipo novo de fato, acrescente à lista:

```yaml
fact:
  type: [role, background, goal, pain, budget]
```

O `check` lê o arquivo toda vez, então já vale na hora. Conte ao seu agente por que o valor novo existe: um comentário ao lado basta.
