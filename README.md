# Funniest One-Line Review of Being Human Wins

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=funniest-review-of-being-human)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/arsalive-dot/funniest-review-of-being-human/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=funniest-review-of-being-human)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/arsalive-dot/funniest-review-of-being-human/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=funniest-review-of-being-human)

A [make.fun](https://make.fun) bounty entry for **Funniest One-Line Review of Being Human Wins**: a program that writes a single-sentence product review of being human, star rating included, as if the whole experience had shipped and one disappointed customer got the last word.

## The entry

> Impressive thumbs, disappointing everything attached: hiccups in quiet meetings, sunburn from optimism, and feelings with no mute button: two stars, both thumbs.

## How it works

`main.py` (Python 3, standard library only) writes the review to `/output/entry.txt` via a temporary file, an atomic `os.replace`, and `chmod 644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
