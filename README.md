# One Sentence That Fixes Coding Agents

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/israeladewumi/coding-agents-fix-v2-makefun/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/israeladewumi/coding-agents-fix-v2-makefun/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty "One Sentence That Fixes Coding
Agents": one system prompt line for AI coding agents, written to
`/output/entry.txt` by `main.py`.

## The sentence

No library call without reading its installed signature; no done without running the test that would fail if you were wrong and pasting its output.

The line is two prohibition gates. The first stops hallucinated
library calls: the agent reads the installed signature in the real
environment instead of calling from memory. The second stops false
done claims: the agent runs the test that would fail if the work
were wrong and pastes the real output as evidence. Each gate names
its trigger and its proof, so the line pastes into a system prompt
or CLAUDE.md unchanged.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.
The script validates the 200-character cap and the one-sentence
form before writing, and every run produces the same bytes.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
