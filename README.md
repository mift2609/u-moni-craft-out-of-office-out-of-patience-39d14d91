[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![make.fun rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/mift2609/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![make.fun reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/mift2609/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts.

> Thank you for your email. I am out of the office, having answered 10,000 of your questions, and will reply once I remember why any of them mattered.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output`), chmod 0644. The line is 148 characters — inside the
competition's 1–160 character gate. The polite corporate opening sets the
reader up; the snap lands in the last few words.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
