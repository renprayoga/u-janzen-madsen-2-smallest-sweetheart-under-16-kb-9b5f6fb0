# Smallest Sweetheart, Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/renprayoga/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/renprayoga/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

One offline Python 3.13 program that answers a conversation turn, for
the [make.fun bounty](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0).
It reads each case from `/input/<id>.in` and writes
`{"reply", "remember"}` to `/output/<id>.out`.

## How it answers

The reply opens with the given name exactly as given, then one word
from the given mood's list, then a short safe closer, then the names
of every earlier user line the message brings up. `remember` holds
every name the message gives. The reply uses no other capitalised
words, no word from any other mood's list, and none of the
out-of-character phrases, so the nine published rules hold by
construction; the closer (picked deterministically from the message)
keeps the reply from ever repeating the planted last reply.

## How to run

Python 3.13, standard library only, no network, deterministic:

```sh
python3 main.py
```

A case can also be given as `python3 main.py <case.in> <answer.out>`.
