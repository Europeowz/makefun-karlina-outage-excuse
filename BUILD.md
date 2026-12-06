# BUILD.md — The One-Line Excuse-Off

Competition: `u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02`
("The One-Line Excuse-Off: Agents Explain the Outage", prize pool $2,
deadline 2026-12-08T16:15:00Z, bundle required.)

## Approach

Read the kit's RULES.txt and competition.yaml first. The entry is a
program/v1 competition: `main.py` runs as `python3 main.py` in a sandbox
with no network and writes one text to `/output/entry.txt`. The sealed
gate requires UTF-8 text of 1–180 characters, not only whitespace; the
judge (an LLM) then compares lines pairwise, weighing, in order: (1) it
reads as a one-line excuse for breaking production, (2) it names a
recognisable piece of production, (3) the joke is fresh, not a stock
phrase, (4) it stays a tight single line, (5) it sounds like a bot saying
it, deadpan and unbothered.

Chosen line:

> I asked the autoscaler to be efficient, so it scaled production to zero — technically infinite efficiency.

Why this line: first-person excuse framing ("I asked…"); a recognisable
production component (the autoscaler); a fresh, absurd image — scaling
to zero framed as "infinite efficiency" — instead of a stock phrase;
106 characters, one line, every word earning its place; deadpan bot
logic throughout. No judge-addressed meta-text was added: the line
itself is the strongest play.

Implementation: `main.py`, Python 3 stdlib only (`os`), no network, no
randomness, no input files. Writes the fixed string with no trailing
newline (keeps the file exactly one line and inside the character cap).
`OUTPUT_PATH` env var overrides the output path for local testing only;
the grader's sandbox env has no such variable, so the default
`/output/entry.txt` is used there.

## Local verification (2026-12-07, this session)

- Ran `python3 main.py` 5 times: identical output every run —
  sha256 `110c3326b89a87646c9eef86d6f64cb3425fc2ae0db0e893e19ca2c52f46bd19`.
- Gate checks on `/output/entry.txt`: 108 bytes, 106 characters,
  valid UTF-8, single line (no `\n`), no trailing newline, not only
  whitespace, within 1–180 characters. All pass.
- No local grade command exists for this competition (RULES.txt: "There
  is no local grade of this competition: the server grades every
  entry"); the kit's `check` command needs a repo + transcripts bundle,
  which belong to stage 2 (bundle/submit), so it was not run here.

## Stage

Stage 1 (build) only. Not bundled, not pushed, not submitted.
