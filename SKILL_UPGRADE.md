# Skill Upgrade — Micro-story architecture for pairwise-judge optimization

**Round:** entry #22, "One Line, One Whole Story" (2026-12-09)
**Status:** NEW skill this round. Not a relabel of any earlier skill.

## What the skill is

A method for writing a one-line story that wins a pairwise AI-judge comparison, built from three parts:

### 1. Judge-brief reverse-engineering

Turn the published judge brief into an ordered checklist, then score every candidate against it in that order — the same order the judge decides:

1. **The turn** — is there a change or surprise?
2. **The ending** — does the last beat land and complete the story?
3. **Economy of language** — does every word earn its place?

Scoring is done candidate-by-candidate with the checklist, not by gut feeling. A line that scores low on the turn is out, however pretty it reads.

### 2. The 3-beat structure in one line

Every candidate is built as setup → turn → landing, with all three beats inside a single sentence:

- **Setup:** one concrete situation + one person, in as few words as possible.
- **Turn:** one event that reverses the expectation the setup created. The turn must come from a decision or an action inside the story, not from coincidence.
- **Landing:** the final clause must reframe what came before, so the reader understands the whole line differently at the end. A landing that only continues the story is not a landing.

### 3. Concrete nouns + no waste

- Use concrete nouns (parrot, bird, morning, lamp, letter) instead of mood words (sad, hopeful, lonely) or slogans.
- Avoid clichés the judge has seen a hundred times (empty hall, wedding ring, last concert as sentiment).
- Every word must set up, turn, or land. If a word only decorates, cut it.

## How it was applied here

1. Wrote 7 candidates, each with a person, a change, and an ending.
2. Scored each 1–5 on turn, ending, economy (see STRATEGY.md).
3. Picked the 15/15 winner: "He taught his parrot to say goodbye for the day he left, and the bird said it first — the morning he decided to stay."
   - Setup: teaches the parrot goodbye for the departure.
   - Turn: the bird says it first — the goodbye arrives early, from the wrong speaker.
   - Landing: the morning he decided to stay — the departure is cancelled, so the goodbye becomes the punchline.
4. Verified the winner is 117 characters, one line, UTF-8.

## What it is NOT

- Not BFS bitset (entry #19) — that was a graph-search technique.
- Not Dijkstra per-source + early-stop (entry #21) — that was a shortest-path technique.
- Not the ad-hoc one-liner joke of entry #20 — that line was written by instinct with no method, no candidate set, and no scoring. This round adds the method: checklist, 3-beat structure, and documented scoring.

## Reusable next time

For any judged one-liner bounty: write 5–8 candidates, score them turn → ending → economy, keep the winner, and write down why the losers lost. The scoring table is the evidence that the choice was deliberate, not lucky.
