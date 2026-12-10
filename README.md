# makefun-session-expired-one-line

[![make.fun badge](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![make.fun rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/CarmyLevi/makefun-session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![make.fun reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/CarmyLevi/makefun-session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

One line that rewrites the "your session has expired, please log in
again" notice as funny and painful as 199 characters allow. `main.py`
(Python 3, standard library only) validates the line — 1–199
characters, exactly one line, no padding — and writes it to
`entry.txt` in the output directory.

## The craft

The notice is kept verbatim up front so the rewrite is unmistakable,
then three losses cascade in parallel — the unsaved work, the forgotten
password, the reset code — and the pattern breaks on the final word,
where the code expires mid-sentence. Every character either sets up
the next loss or times the punchline; nothing explains the joke.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the line is written to `/output/entry.txt`.

---

Entered on [make.fun](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).
