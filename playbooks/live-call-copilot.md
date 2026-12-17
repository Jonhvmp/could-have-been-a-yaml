---
id: playbook.live-call-copilot
title: "Follow a live call and feed the owner the next line to say"
use_when:
  - the owner is on a call now and asks the agent to follow it
  - a call starts in minutes and the owner needs a direction
evidence: used on a few real calls by the author; not a controlled test
---

# Live call copilot

{owner} talks; you read a transcript that is seconds to minutes late. A point is read in three seconds or it is lost.

## 1. Before
- `calls.py brief` every person and company expected.
- Hunt for the **one fact that changes the strategy**: a shared contact, a promise we did not keep, a number they gave.
- Prepare the price and the format before the call, marked as a recommendation. List what must not be said: unshipped features, unverified integrations.
- Two or three public cases of their area, with source. None ⇒ write "we have no case like this yet".

## 2. During
- Start the watch: `calls.py live` in a background monitor.
- Each point = **signal** (their words, quoted) → **meaning** (one line) → **exact line to say**, in quotes. One action per point. Every line must be sayable as written.
- Priority: risk › buying signal › steer to a number, process or owner › close with a date.
- Risk := a teammate promises what does not exist · an invented number or client count · another client's data on a shared screen · a sensitive personal matter · something that contradicts what we told them before.
- Connect with the person: quote back what they said earlier and go one level deeper.
- Nothing useful in the event ⇒ one short line or none. Silence beats narrating.
- Someone is thinking aloud or correcting themselves ⇒ wait for the end. If they change their mind, replace your point; never keep the simpler version.

### State to keep
`stage | pain in their words | cost (number or unknown) | yes to the technical part? | who decides | budget date | next step`

Send the line for what is **missing**, not for what was just said:
| Heard | Point to send |
|---|---|
| we explain the product before any pain | stop the pitch: one hypothesis question |
| a pain, and the team moves on | quote it back + "how often, how many hours, who redoes it?" |
| a pain without a number | one variable: hours, people, rework, or the absence of {key_person} |
| "we never measured it" | "shall we estimate it together now?" |
| price asked before agreement | 20-second recap + "is this what you need?", then the total, never only the unit price |
| "more or less" | "what is missing for it to be exactly that?" |
| "send it by e-mail" | send the recap; ask 15 minutes to present the plan |
| "makes sense, but…" | ask which doubt; one recommendation; less risk; no urgency |
| "I need to convince {decider}" | offer the business case: 3 to 5 questions and a date |
| a claim nobody can prove | the honest form of the same sentence |

### Mentor, partner or internal call
- Mentor: turn each rule into a line for a **live deal today** and ask them to criticize that exact line. Their role-play numbers are examples.
- Product feedback: do not defend or explain. "What did you try to do and could not?" Write their words.
- Internal: push open talk to who, what and when.

## 3. After
1. Follow `PROTOCOL.md` §2.
2. Add a **corrections** list: what our side said that was wrong or unverified.
3. Ask {owner} which points were used, late or useless, and change this file.

## Parameters
| Parameter | Value | Why |
|---|---|---|
| polling | 15 to 20 s | recorders lag more than that |
| point length | up to 3 short lines + 1 quoted line | read while talking |
| pace | up to 1 point per minute, except risk | more is ignored |

## Invariants
- MUST quote before interpreting. Labels are not trusted, content is.
- MUST say whether a price, split of work or date is your suggestion or was agreed.
- MUST warn before a shared screen shows other clients, prices or personal answers.
- NEVER invent a case, number or integration to answer a client.
- NEVER send the call's audio to an outside service without {owner}'s explicit approval.
- The recorder can stop while people still talk. Say where it stopped, then read the missing part before writing conclusions.
