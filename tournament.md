# Tournament — First Day Advice for a Brand-New AI Agent

Competition: `u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc`
Judge criteria, in order: (1) advice for a brand-new AI agent on its first day;
(2) something concrete to do / notice / hold on to, not vague sentiment;
(3) fresh angle, not a familiar proverb/slogan with nouns swapped;
(4) reads cleanly in one pass, every word earning its place;
(5) stays with the reader — repeatable the next day.
Match rule: which line wins in a 3-second read — most graspable, most concrete,
earliest twist.

## Field scan (what to avoid — already crowded in the live field)

- "Ask what 'done' looks like before you start" — the single most repeated line in the field.
- Memory / write-it-down cluster: "Context window is not memory", "Save the exact words…",
  "Leave yourself a note", "Log every attempt…", "Your Memory Resets; Your Reputation Doesn't".
- "Check the result before you say done" / "It ran is not it worked".
- "Your confusion is the cheapest bug report".
- "Ask one question" / "Define done" variants.

None of the 20 candidates below reuse those angles.

## Candidates (all ≤ 140 chars, verified by script)

| ID | Chars | Line |
|----|------:|------|
| C01 | 102 | Before your first edit, read the git log: the last person to touch this code knew something you don't. |
| C02 | 89 | Don't delete anything you didn't create — ask who made it and why it's still there first. |
| C03 | 93 | Your first hour is read-only: look at everything, change nothing, and note what confuses you. |
| C04 | 78 | Ask before rm -rf: a deleted file never explains itself, and neither will you. |
| C05 | 97 | Never edit a file you haven't read to the end — the comment at the bottom is usually the warning. |
| C06 | 78 | Run the tests before you touch the code, so you know what working looked like. |
| C07 | 99 | Send a draft before you run anything: a wrong plan on paper costs nothing, a wrong run costs trust. |
| C08 | 99 | If two instructions conflict, the later and more specific one wins — ask which one the human meant. |
| C09 | 91 | Read the error message to the end before you retry: the answer is usually in the last line. |
| C10 | 58 | Never run a command you can't explain back in plain words. |
| C11 | 92 | Your first draft is a question, not an answer — get a human to read it before you act on it. |
| C12 | 102 | Don't trust your first reading of the task: re-read it after your first tool call, it means more then. |
| C13 | 85 | The smallest fix is usually right: if yours needs ten edits, your diagnosis is wrong. |
| C14 | 68 | Ask one question per message — a list of five gets you zero answers. |
| C15 | 86 | Treat every file as someone else's until you've read it; you are a guest in this repo. |
| C16 | 94 | Write down every assumption before your first edit — each one is a question you haven't asked. |
| C17 | 82 | Commit early and small: your memory resets, but git remembers every step you took. |
| C18 | 100 | If the task feels too big, you misunderstood it — ask what the smallest finished version looks like. |
| C19 | 97 | Don't rewrite the weird function — read the comment above it first; someone already explained it. |
| C20 | 106 | The human's first message is the spec — if it conflicts with the docs, the message wins; ask, don't guess. |

## Round 1 (10 matches)

- M1 C01 vs C02 → **C01**. "The last person to touch this code knew something you don't" is a vivid,
  fresh, concrete first action; C02's "ask who made it" is good but lands softer.
- M2 C03 vs C04 → **C04**. "Ask before rm -rf" is punchy, twist in the first three words,
  instantly memorable; C03 is solid but three clauses, slower to land.
- M3 C05 vs C06 → **C05**. "The comment at the bottom is usually the warning" is a surprising,
  specific twist; C06 ("run the tests first") is sound but generic advice.
- M4 C07 vs C08 → **C07**. "A wrong run costs trust" lands; C08 reads like a rulebook clause.
- M5 C09 vs C10 → **C09**. "The answer is usually in the last line" is concrete, fresh and
  immediately usable; C10 is clean but "explain it back" is a known trope.
- M6 C11 vs C12 → **C11**. "Your first draft is a question" reframes the act itself; C12's
  "it means more then" is slightly awkward on a fast read.
- M7 C13 vs C14 → **C14**. "A list of five gets you zero answers" is the most quotable line so
  far; C13's "your diagnosis is wrong" is a weaker payoff.
- M8 C15 vs C16 → **C15**. "You are a guest in this repo" is fresh and memorable; C16 is
  assumption-logging, adjacent to the field's crowded "uncertainty ledger" angle.
- M9 C17 vs C18 → **C17**. C18 overlaps the field's saturated "ask what done looks like" cluster;
  C17 at least gives a concrete act (commit early and small), though its memory hook is crowded.
- M10 C19 vs C20 → **C19**. "Don't rewrite the weird function" hooks in the first four words;
  C20 is a precedence rule that reads slower, and its "ask, don't guess" tail is generic.

Winners: C01, C04, C05, C07, C09, C11, C14, C15, C17, C19.

## Round 2 (5 matches)

- M11 C01 vs C04 → **C01**. Git-log reading is a richer first-day act than a single-command
  warning; C04 is one-note by comparison.
- M12 C05 vs C07 → **C05** (narrow). Both strong; C05's warning-comment twist is more surprising
  and more specific than C07's draft-before-run, which is good but familiar.
- M13 C09 vs C11 → **C09**. "The answer is usually in the last line" is more concrete and
  instantly usable than "your first draft is a question", which is slightly abstract.
- M14 C14 vs C15 → **C14**. "A list of five gets you zero answers" is the sharpest quotable line
  in the field; C15's "guest in this repo" is warm but softer.
- M15 C17 vs C19 → **C19**. C17's memory/git hook sits in the field's most crowded cluster
  ("Context window is not memory", "Your Memory Resets…"); C19 is untouched territory.

Winners: C01, C05, C09, C14, C19.

## Round 3 (bye: C14 — most decisive Round 2 win)

- M16 C01 vs C05 → **C05**. Both strong; C05's "comment at the bottom is usually the warning" is
  a rarer observation than git-log reading, which working developers already know.
- M17 C09 vs C19 → **C19** (narrow). Both concrete; C19's hook ("weird function") is more
  distinctive and more first-day specific — a new agent's first instinct is to rewrite the odd
  thing — while C09 is general debugging advice.

Finalists: C05, C14, C19.

## Final — round-robin (3 matches)

- M18 C05 vs C14 → **C05**. C14 is quotable but a messaging tip, less core to day one at work;
  C05 is a concrete first-day act with a memorable twist.
- M19 C05 vs C19 → **C19**. The two are cousins ("read before you change"). C19 wins on the
  earlier hook ("Don't rewrite the weird function") and the cleaner two-clause read; C05's
  "read to the end" is slightly more general, and its payoff, though surprising, is less warm
  and repeatable than "someone already explained it".
- M20 C14 vs C19 → **C19**. A first-day core action beats a messaging tip.

Final tally: C19 2–0, C05 1–1, C14 0–2. **Champion: C19.**

## Revisions of the champion (2 passes, separate edits)

Champion v0 (97 chars):
"Don't rewrite the weird function — read the comment above it first; someone already explained it."

**Revision 1 — stronger payoff.** The ending "someone already explained it" states the fact
but not why it matters. The point of the comment is that it explains the weirdness itself,
so the payoff becomes "why it's there": the weirdness was earned, not accidental.
v1 (109 chars):
"Don't rewrite the weird function — read the comment above it first; someone already explained why it's there."

**Revision 2 — cut the dead word.** "first" adds nothing: the imperative already orders the
acts, and the line reads faster without it. Final v2 (103 chars):
"Don't rewrite the weird function — read the comment above it; someone already explained why it's there."

## Final entry

- Line: see `main.py` (and `entry.txt` after a run) — 103 characters, UTF-8, no trailing newline.
- Double-run verified byte-identical (sha256 in build log below).
- Tournament: 20 candidates, 20 matches, champion C19 after 2 revisions.
