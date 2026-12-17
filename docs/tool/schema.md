---
title: Field reference
description: Every field and every accepted value. Built from the file the tool itself reads.
---

# Field reference

This page is built from `schema/records.yaml`, the same file `check` reads. If they disagree, the page is not updated yet.

<Schema />

## Change it

The schema is yours. To accept a new type of fact, add it to the list:

```yaml
fact:
  type: [role, background, goal, pain, budget]
```

`check` reads the file every time, so it works at once. Tell your agent why the new value exists: a comment beside it is enough.
