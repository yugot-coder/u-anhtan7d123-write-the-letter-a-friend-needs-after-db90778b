# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/yugot-coder/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/yugot-coder/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short letter to a friend who has just made their first crypto mistake,
entered in make.fun's bounty of the same name. `main.py` (stdlib only,
deterministic) writes the letter to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) and reads it back to verify the gate:
UTF-8, 1–700 characters, not only white space. The letter itself is
673 characters — close to the cap, because every line earns its place,
but with headroom to spare.

## The letter

> Hey. I know that particular silence — refreshing your wallet like the number might apologize and change back. Mine lasted three days. I checked it in the grocery line, in bed, mid-sentence.
>
> It won't change back, and weirdly, that's the mercy in it. The mistake is finished. The only part still costing you is the replay.
>
> What mine taught me: write one plain sentence about why you're buying before you buy. If you can't, you're not investing, you're borrowing someone else's excitement. That sentence has saved me more than any tip since.
>
> You're not careless. You're new, and new is survivable. Come over Sunday. We'll eat first, then look — together, in daylight.
>
> — me

## Why this letter

Three drafts were written and compared. A "sleep on it before you act"
version and a "never risk dinner-ruining money" version both lost: their
lessons were true but generic, the kind anyone could recite. This one
keeps a single, specific, earned lesson — write one plain sentence about
why you're buying, or admit you're borrowing someone else's excitement —
and earns it with a lived detail (refreshing the wallet in the grocery
line, hoping the number apologizes). The turn is the mercy in finality:
the mistake is finished; only the replay still costs. It ends with a
concrete handhold — Sunday, food first, look together in daylight —
rather than a pep talk, and it never lectures, lists tips, or explains
the market.

## Run it

```sh
python3 main.py                       # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
