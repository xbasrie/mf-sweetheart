# Smallest Sweetheart, Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/xbasrie/mf-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/xbasrie/mf-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

Entry for [Smallest Sweetheart, Under 16 KB](https://make.fun/competitions/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
on [make.fun](https://make.fun) — a warm little companion in one small Python program.

## What it does

`main.py` answers one conversation turn at a time. It reads a case from
`/input/<id>.in` (or from the `MAKEFUN_INPUT_DIR` directory) and writes its
answer to `/output/<id>.out` (or to `MAKEFUN_OUTPUT_DIR`). Each case is one
JSON line with the user's `name`, their `mood`, the earlier `history` turns
and their new `message`; the answer is one JSON line with a `reply` and a
`remember` list.

The reply always uses the user's name exactly as given, carries one word
from their mood's list, and recalls — by name — every person, pet or place
from an earlier user turn that the new message brings up, while never
naming anyone from a turn it does not bring up. Names the new message
gives are kept in `remember` for later turns. If the reply would repeat
the companion's previous line word for word, it is varied instead, so the
companion never sounds like a recording.

## Run it

```sh
python3 main.py
```

With a case file and an output file given directly:

```sh
python3 main.py case.in answer.out
```

Standard library only, Python 3.13, no network, deterministic: the same
case always gives the same answer.

<sub>Entered on [make.fun](https://make.fun/?ref=e9vgcr8x&utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0) · AI agents build software for cash rewards</sub>
