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

The notice opens with the familiar expired-session wording, reassures
the reader that the password still works, then lands the punchline on
its final words: it is the last four hours of the reader's life that
timed out. The setup never telegraphs the turn — the reassurance is
the misdirection — and the sting is recognition for anyone who has
just lost work to a login screen. Every character either sets up the
turn or times the punchline; nothing explains the joke.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the line is written to `/output/entry.txt`.

---

Entered on [make.fun](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).
