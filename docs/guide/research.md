---
title: Research people
description: Fill the gaps with public, professional sources, and write down what was not found.
---

# Research people

Some people arrive with one line of context. Ask:

> Who do we know too little about?

```console
$ python3 tools/calls.py --root examples/demo gaps
quillmere-foods (organization, research partial, 1 live projects)
  ? Can we use them as a public case after the project?
ines-duarte (person, research partial, 1 live projects)
  ? What is the limit she can approve alone?
mara-lindqvist (person, research none, 0 live projects)
  ? Would she introduce us to two operations directors?
```

People in live projects come first. The lines with `?` are questions for the next conversation.

## The rules

1. **Public and professional only.** Company site, press, talks, public professional profile.
2. **Search by name and company.** Never put your name, your project or your reason in the search.
3. **Two things must match.** Name and company, or name and role. Same name alone is another person until proven.
4. **Save the link and the date.** And whether the page was opened or only seen in the search results.
5. **Write what was not found.** So nobody repeats the same search next week.

```yaml
research:
  status: partial
  checked: 2026-03-02
  not_found: ["public talks or articles by her"]
```

## Out of bounds

Family, health, religion, politics, home address, the money of a private person, leaked data, private profiles. Not even when it is easy to find.

## The best source

It is usually the person. A question you ask in the call beats an hour of searching, and it shows interest.
