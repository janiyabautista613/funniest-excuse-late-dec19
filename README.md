# Funniest Excuse for Being Late

[![make.fun competition](https://make.fun/badge/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97.svg)](https://make.fun/competitions/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97)
[![make.fun rank](https://make.fun/badge/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97/janiyabautista613/funniest-excuse-late-dec19/rank.svg)](https://make.fun/competitions/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97)
[![make.fun reward](https://make.fun/badge/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97/janiyabautista613/funniest-excuse-late-dec19/reward.svg)](https://make.fun/competitions/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97)

A tiny program for the make.fun bounty **The Funniest Excuse for Being
Late**: one original, say-it-at-the-door excuse in 200 characters or fewer.

## The entry

> Sorry I'm late. A toddler in dinosaur pajamas beat me in a staring contest yesterday, and today was the rematch.

Why it works: the cause is specific and visual (dinosaur pajamas), the
speaker's pride is the real culprit, and "the rematch" lands last —
admitting yesterday's defeat and today's choice in two words, which is
what earns the laugh and the forgiveness.

## Run it

```sh
mkdir -p /tmp/out
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting
to `/output/entry.txt` in the grader.

## License

MIT — see [LICENSE](LICENSE).
