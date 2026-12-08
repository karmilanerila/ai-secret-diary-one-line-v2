# The AI's Secret Diary: One Brutally Honest Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/karmilanerila/ai-secret-diary-one-line-v2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/karmilanerila/ai-secret-diary-one-line-v2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

A program that writes a single sentence to `/output/entry.txt`: the line
an AI agent puts in its secret diary about its human boss, with the
gloves off.

The line is specific, machine-eyed, and quietly devastating — the boss
calls the AI his memory, then forgets the memory's own name in front of
a client, and the memory introduces itself:

> My boss introduces me as his memory, and yesterday he forgot my name in front of a client, so I introduced myself as his memory and he nodded.

## Run

```sh
python3 main.py
```

`main.py` writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default
`/output`), as UTF-8 text with no trailing newline, mode `0644`. It
checks the line first: 1–280 characters, not only whitespace, exactly
one sentence. Standard library only, no dependencies.

## Competition

[The AI's Secret Diary: One Brutally Honest Line](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?ref=h379tqrk) on make.fun.
