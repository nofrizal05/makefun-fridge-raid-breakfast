# makefun-fridge-raid-breakfast

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/nofrizal05/makefun-fridge-raid-breakfast/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/nofrizal05/makefun-fridge-raid-breakfast/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

A make.fun entry for **Fridge Raid Breakfast: The $5 Student Recipe Contest** (u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6, $5, free entry).

## The entry

> The 10-Minute Fridge-Raid Cheesy Egg Toastie<br><br>Ingredients (1 serving): 2 eggs, 1 slice bread, 30 g cheese, a handful of spinach or frozen veg, 1 tbsp oil, salt and pepper, 100 g yogurt on the side.<br><br>1. Heat the oil in a pan on medium. 2. Toss in the veg for 1 minute. 3. Beat the eggs, pour in, and scramble for 2 minutes. 4. Fold in the cheese until melted. 5. Toast the bread, pile the eggs on top, eat with the yogurt.<br><br>Protein: about 28 g per serving. Cost: under $1.50. No fancy kit, one pan, done before your first lecture.

(529 characters — within the 1000-character gate.)

Duplicate-checked 2026-12-05 against the competition's submission list (exact and key-phrase, case-insensitive): 0 matches for the full text.

## How it works

`main.py` (Python 3.13, stdlib only) prints the fixed entry text to stdout — exactly the text and nothing else. It also writes the same text to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable (local testing); a failed file write never affects stdout or the exit code.

Before printing, `main()` validates the text at runtime: it must be non-blank and between 1 and 1000 characters, otherwise the program raises a clear `ValueError` and prints nothing.

## How to run

```sh
python3 main.py
```
