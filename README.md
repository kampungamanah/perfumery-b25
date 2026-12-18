# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/kampungamanah/perfumery-b25/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/kampungamanah/perfumery-b25/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A short, original DIY perfume recipe inspired by Libre's public notes, written
for a beginner at a kitchen table. It is an inspired-by interpretation, not the
proprietary formula.

The entry program (`main.py`) writes one 791-character recipe to
`/output/entry.txt`. The recipe covers one 10.00g bottle with every ingredient
in grams:

- **Top:** lavender, mandarin, blackcurrant, petitgrain
- **Heart:** orange blossom, jasmine (lavender blooms here too)
- **Base:** white musk, vanilla, cedar, ambergris accord
- **Carrier:** perfumer alcohol

It gives four numbered mixing/maceration steps (14 days dark maceration, daily
shaking for 7 days, 2 days rest), two fix-ups (too sharp / too soft), and one
clear patch-test safety note with a flammability warning.

## Run

```bash
python3 -P -s main.py
```

The program self-checks before writing: length within the 1-800 character
gate, all ten public notes present, top/heart/base sections present, the gram
formula sums to exactly 10.00g, and the patch-test and maceration content is
included. It then verifies the written file matches the checked text.

## License

MIT — see `LICENSE`.
