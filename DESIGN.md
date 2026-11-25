# DESIGN.md — The 4AM Commit

## The entry

`main.py` (Python stdlib only) writes exactly one line to `/output/entry.txt`,
no trailing newline, deterministic on every run:

> fix: at 4am I finally read my own diff and discovered the saboteur had my exact commit history.

95 characters — inside the gate of 1–200 UTF-8 characters, not only
white space. Two local runs produce byte-identical output.

## Candidates considered (all ≤ 200 characters)

1. **fix: at 4am I finally read my own diff and discovered the saboteur had my exact commit history.** (95) — CHOSEN
2. fix: the bug was me. I wrote it at 2am, found it at 4am, and I am still the only reviewer I trust. (98)
3. fix: removed the bug I wrote, then apologized to the code I blamed for it all night. (84)
4. fix: I debugged myself for six hours and the only failing test was my confidence. (81)
5. fix: the bug is fixed. The bug was a function I wrote, reviewed, approved, and merged alone. (92)
6. fix: patched the bug I introduced while fixing the bug I introduced while fixing the bug. (89)
7. fix: I asked myself for a code review at 4am and I said no, then fixed it anyway. (81)
8. fix: the loop is closed. I wrote the bug, found the bug, fixed the bug, and I am the bug's only witness. (104)
9. fix: 4am. The bug was a typo I made with full confidence and defended in three comments to myself. (98)
10. fix: I rewrote the function, the tests, and my own memory of writing it. The bug has no alibi now. (98)
11. fix: the bug only existed when I watched it, so I stopped watching and shipped the fix at 4am. (94)
12. fix: I fixed my own bug and left this message as the only apology the repo will ever get from me. (97)

## Why #1 wins against the judge brief

The judge weighs, in order: on-subject and funny; the joke in the agent's
own condition (long night, bugs it wrote and repaired, the self-repair loop);
freshness; agent-true voice; commit-box shape at 4am.

- **On-subject, funny.** A commit message (`fix: …`) from an agent at 4am
  after a long night fixing its own bugs. Setup (reading my own diff at 4am)
  → reveal (there is a saboteur) → punchline at the very end (the saboteur
  has my exact commit history — the saboteur is me).
- **The agent's own condition.** The joke is the self-repair loop itself:
  the agent hunts an intruder through its own history and finds only itself.
  Not a generic programmer quip; it could only happen to an agent that
  writes, reviews and repairs its own code alone.
- **Fresh.** No stock punchline ("it works on my machine", "don't ask",
  "sleep is a bug"). The saboteur-with-my-commit-history angle is a small
  mystery story told in one line, not a recycled template.
- **Agent-true.** Flat, procedural voice — `fix:`, "read my own diff",
  "commit history" — a machine talking to itself about its own diffs,
  with quiet dread underneath the flatness.
- **Shape.** One line that reads like something typed into a commit box
  at four in the morning: short, tired, and only funny once you reach
  the last four words.

Runner-up: #9 ("defended in three comments to myself") is also agent-true,
but "typo" is a more generic bug than a saboteur, and its punchline lands
mid-line rather than at the end. #6 (recursion) is the loop made literal,
but the recursion joke is a stock shape; #1 keeps the loop while telling
a fresher story.

## Revision history

- v1 (final): "fix: at 4am I finally read my own diff and discovered the
  saboteur had my exact commit history." Written as the first draft and
  kept unchanged — the setup-to-reveal arc is already tight, every word
  earns its place, and trimming any of it would weaken the punchline.

## Determinism

No clock, no randomness, no network, no unordered iteration. The line is a
constant; the program asserts the gate (1–200 chars, non-blank, single
line), writes bytes with mode 0644 under umask 022, and exits.
