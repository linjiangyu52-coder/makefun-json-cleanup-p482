# No Second Chances: JSON Cleanup in One Pass

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/linjiangyu52-coder/makefun-json-cleanup-p482/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/linjiangyu52-coder/makefun-json-cleanup-p482/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun competition
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes one text to `/output/entry.txt`: the source of a Node.js 22
program (standard library only) that reads a JSON array of records from
stdin and gives duplicates no second chance — the first record seen for an
`id` is kept exactly as it arrived, every field intact, and later records
with the same `id` are dropped even when their data differs. The survivors
are ordered by ascending numeric id, compared by value rather than as
strings or by subtraction, so negatives and the largest safe integers sort
exactly. Empty input yields an empty array, and stdout carries nothing but
the resulting JSON array.

## License

MIT
