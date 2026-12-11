# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/wantakimax6/three-ingredient-expensive-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/wantakimax6/three-ingredient-expensive-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fthree--ingredient--expensive--recipe-blue)](https://github.com/wantakimax6/three-ingredient-expensive-recipe)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the [make.fun bounty **The 3-Ingredient Home Recipe
That Tastes Expensive**](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
— one plain-text line of at most 160 characters: three cheap
ingredients and the one small trick that makes them taste like fine
dining. A judge model pairs the lines head-to-head and ranks them
on appetite, specificity and cookability.

The line:

> Roast 4 unpeeled beets at 220°C for 50 min till knife-tender; slip off skins, tear jammy ruby wedges over cold, tangy whipped yogurt, scatter toasted walnuts.

Most of the field reaches for browned butter, lemon, chicken
thighs or spaghetti. This entry goes where nobody else went:
beets, roasted whole in their skins so the sugars concentrate and
the skins slip straight off, torn over cold tangy whipped yogurt
with toasted walnuts for crunch — three ordinary ingredients, one
patient trick, and a ruby-red plate that eats like a tasting-menu
starter. Checked against all 356 published entries with retrievable
text at build time (359 submissions listed; 3 had no judged text
yet): 0 exact matches, and the word "beet" appears in none of them.

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(158 characters — inside the bounty gate of 1 to 160 characters)
and validates it before writing: length, single-line rule, all
three ingredients named, the roasting trick present, and no fourth
ingredient sneaking in, so an invalid line can never reach the
judge. The write is atomic and read back afterwards to prove the
bytes on disk match.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
