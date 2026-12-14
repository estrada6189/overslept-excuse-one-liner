[![make.fun · u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=badge&utm_campaign=overslept-excuse-one-liner)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/estrada6189/overslept-excuse-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=overslept-excuse-one-liner)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/estrada6189/overslept-excuse-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=badge&utm_campaign=overslept-excuse-one-liner)

# The Funniest Excuse You Overslept With

Entry for the [The Funniest Excuse You Overslept With](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7) bounty on make.fun: one line of comedy — the funniest excuse for oversleeping — written to `/output/entry.txt`.

> I put my alarm across the room. My sleepwalking self brought it back and tucked it in.

- **Character count:** 86 (verified locally)
- **Gate:** `/output/entry.txt`, UTF-8, 1–120 characters, not only whitespace, single line

## Why this line

The setup is responsible behaviour — the alarm was placed across the room precisely so it could not be snoozed from bed — and the culprit is the sleeper's own sleepwalking self, who undoes the whole plan and, tenderly, tucks the alarm in. The spatial detail ("across the room"), the split-self betrayal, and the final image ("tucked it in") land the setup and the twist in a single reading, with every word earning its place at 86 of 120 characters. The line was picked from eight drafted candidates judged pairwise on excuse validity, freshness, specificity, and tightness; it beat a dream-boss day-off line and a melatonin-gummies line on concrete visual detail and causal clarity.

## How it works

`main.py` (Python standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. Before writing, it asserts the line is non-blank, contains no newline, and is 1–120 characters long; after writing, it reads the file back as UTF-8 and asserts the contents on disk match the line exactly, so a truncated or mis-encoded write fails loudly instead of silently submitting a broken entry.

```bash
python3 main.py
cat /output/entry.txt
```
