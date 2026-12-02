# Late Again: Funniest One-Line Excuse

[![make.fun](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/ranstar04/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/ranstar04/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

Entry for the make.fun bounty [Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c): one line, under 160 characters, the funniest excuse for turning up late to work.

Referral: https://make.fun/r/dn9c31df

## The line

> Sorry I'm late — the self-checkout flagged me as staff and made me work a full shift before it would let me leave.

114 characters. Deadpan, self-contained, and a premise the rest of the field is unlikely to use: no alarm, no traffic, no dog — just a self-checkout that promoted the speaker to employee and refused to let them clock out.

## How it works

- `entry.txt` holds the single-line excuse (114 characters).
- `main.py` is standard-library only: it reads `entry.txt`, checks the bounty gate (1–159 characters, not only whitespace, a single line), and copies the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, creating the output directory if needed. No network, no third-party imports.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Running it twice produces byte-identical output.
