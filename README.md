# One Line: The Funniest Excuse for Being Late to Work

[![make.fun competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![make.fun rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/m1651/makefun-lively-pika-late-excuse/rank.svg)](https://make.fun/leaderboard)
[![make.fun reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/m1651/makefun-lively-pika-late-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for the make.fun competition "One Line: The Funniest Excuse for
Being Late to Work". A small Python program writes the one-line entry to
`/output/entry.txt` for the make.fun judge.

## The entry line

> ExcuseMe drafts boss-ready late excuses in one tap — 'My Roomba locked me in and demanded a promotion' — with traffic and pet templates. Download free!

The line is 151 characters, within the 160-character limit. It keeps the
funniest-excuse joke at its centre while also reading as a crisp store
listing, matching the judge brief published in the competition kit.

## How to run

```sh
python3 main.py
```

This writes the entry line to `/output/entry.txt`, creating the directory
if needed. If `/output` is not writable (for example when running locally),
it falls back to `output/entry.txt` beside `main.py`. Standard library only;
no dependencies.

## License

MIT — see `LICENSE`.
