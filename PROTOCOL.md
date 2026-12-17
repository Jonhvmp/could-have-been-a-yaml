---
id: root.protocol
kind: protocol
title: How agents capture, research, update and retrieve
summary: Deterministic rules for writing to the calls base.
---

# Protocol

## 1. Identity
- meeting_id := `{yyyy-mm-dd}-{english-slug}`; the slug names company or person + topic.
- person_id, org_id, project_id := lowercase kebab-case, stable forever. Renamed company ⇒ keep the id, add the name to `aliases`.
- Before creating a record: `calls.py find {name}`. Transcribers misspell names, so look in `aliases` too. Same person ⇒ add an alias, NEVER a second file.
- Not sure two names are one person ⇒ keep them apart and write the doubt in `open_questions`.

## 2. After a meeting (same session)
1. `calls.py new meeting {meeting_id}` → creates the folder from the template.
2. `calls.py pull {meeting_id}` → saves the transcript word for word (it joins consecutive lines of one speaker and adds a header). Other recorder: write `transcript.md` by hand, one line per turn, `[mm:ss] who: text`, with the recorder and its known errors in the header. When an improved version exists, it replaces the live one (`--force`).
3. `meeting.md` → frontmatter first (participants, organizations, projects, one-line `summary`), then the body: what was said, decided, promised, corrections of what our side said wrong, open items.
4. **People**: every participant gets a record (`calls.py new person {id}`). Add only new facts, each with `src: {meeting_id}`. Fact contradicted ⇒ set `until` on the old one, add the new one. NEVER delete silently.
5. **Organizations and projects**: update `status`, `stage`, `next_step`.
6. **Ledger**: each decision → `decisions.yaml` (with `replaces`). Each promise → `commitments.yaml`. Idea or role-play number ≠ decision.
7. **Research queue**: new or thin person → §4.
8. `calls.py index && calls.py check` → MUST print `ok`.
9. Tell {owner} in ≤ 5 lines: decisions, what they owe, what stayed open.

Many old calls in `inbox/` ⇒ oldest first, because later calls correct earlier ones. Old promises nobody checked ⇒ `unverified`, not `open`.

## 3. Live meeting
1. `calls.py brief` for everyone expected, before it starts.
2. `calls.py live` in a background monitor; one event per batch of new lines. `END_OF_CALL` ends it. No background monitor ⇒ `live --once --since {mm:ss}` each time {owner} asks.
3. Load `playbooks/live-call-copilot.md` for any call, plus `playbooks/pain-first-call.md` when someone may buy.
4. Each point you send SHOULD use a fact of this base: their words, a past promise, a number they gave.

## 4. Research a person or company
Run when `research.status` ≠ `done` and the person matters to a live project, or {owner} asks.
1. Read what the base already has. List what is missing for the next conversation: role, what they decide, background, what they said in public about the topic.
2. Search public **professional** sources: company site, press, talks, public professional profile. Query with name + company only. NEVER put {owner}'s name, project or reason in the query.
3. Match before saving: name **and** company (or role) must agree. Only the name agrees ⇒ not a match, write it in `not_found`.
4. Save each finding as a fact with the URL and `checked` date. `read: page` if you opened it, `read: search-result` if you only saw the result.
5. Nothing found ⇒ `status: partial`, fill `not_found`, so nobody repeats the same search. Next best source is the person: write the question in `open_questions`.
6. Out of bounds: family, health, religion, politics, home address, money of a private person, leaked data, private profiles.

## 5. Truth rules
- `confidence`: `high` = said by the person or read at the source; `medium` = said by someone else, or an automatic label; `low` = inference, MUST say so in the claim.
- A quote keeps the original words. Fixing a transcriber's error ⇒ put the fix in brackets.
- Numbers keep who said them. A number used as an example is marked `example`.
- What is true today lives in records and ledger. `meeting.md` is history: fix mistakes, never update it with later events.
- Commitment status: `open`, `done` (with `evidence`), `dropped`, `unverified` (old item nobody checked). NEVER mark `done` by assumption.

## 6. Keep it light
- Record > 120 lines ⇒ move detail to the meeting and keep the fact.
- Do not repeat in a person what belongs to the company or project. Link by id.
- Project finished or lost ⇒ `status` + reason; move to `archive/` only when {owner} asks.
