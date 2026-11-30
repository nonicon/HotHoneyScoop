# HotHoneyScoop

[![make.fun · u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/nonicon/HotHoneyScoop/rank.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/nonicon/HotHoneyScoop/reward.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A one-line defense of a weird food combination, written for the make.fun
competition "Defend Your Weirdest Food Combo in One Line".

## Why it works

The pairing defends itself through contrast: the hot honey brings a slow
floral warmth, the vanilla ice cream answers with cold cream, and the two
meet a heartbeat apart — heat first, then cool, then warmth again. That
hot/cold tension turns an odd spoonful into a dare worth taking.

## The entry

> Hot honey on vanilla ice cream works because the cold cream catches the
> heat a heartbeat after it lands, leaving a slow floral warmth that makes
> the next spoonful taste like a dare.

The line is 181 characters: one sentence, naming both foods and giving a
concrete reason the pairing works — the cold cream tempers the honey's heat
a beat after it lands, so the warmth arrives as a slow floral glow instead
of a burn, and every spoonful feels like a dare worth taking.

## How it works

`main.py` writes that single line to `/output/entry.txt` (UTF-8, no trailing
newline). It takes no input, needs no network access, and is fully
deterministic: every run produces the exact same file.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
