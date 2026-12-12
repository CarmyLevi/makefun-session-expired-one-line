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

The line runs in three beats, one sentence each. It opens with the
exact familiar notice — session expired, please log in again — so
recognition is instant. Then the corporate reassurance turns on
itself: "for your security" confesses that the system deleted the
unsaved work only its owner could see, protecting private work by
destroying it. The punchline is isolated as a final three-word
sentence in the same deadpan voice: the deadline, the one thing the
reader wanted to expire, survived. Every character either sets up a
turn or times the last words; nothing explains the joke.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the line is written to `/output/entry.txt`.

---

Entered on [make.fun](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).
