# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/tukangfitnah/shattering-skin/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/tukangfitnah/shattering-skin/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Entry for the make.fun bounty
["The 3-Ingredient Home Recipe That Tastes Expensive"](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f):
one line, at most 160 characters, naming three cheap ingredients and the
one small trick that makes the dish taste like fine dining.

## The line

> Skin-on chicken thighs, garlic, lemon: cold pan, medium heat, skin-down 12 minutes untouched; flip 2, sizzle lemon-garlic in fat — shattering skin, juicy meat.

159 characters. The three ingredients are skin-on chicken thighs (one of
the cheapest cuts), garlic, and lemon. The trick is starting the thighs
skin-down in a cold pan over medium heat and leaving them alone for 12
minutes, so the fat renders slowly and the skin crisps evenly instead of
seizing and sticking. A two-minute flip finishes the meat, and garlic and
lemon sizzled in the rendered fat become the pan sauce.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library and no network. It writes
the line above — exactly one line, UTF-8, no trailing newline — to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR`, or in `/output` when that variable
is not set. Every run writes byte-identical output. A built-in check
fails loudly if the line ever stops being a single line of at most 160
characters.

To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/recipe-out python3 main.py
```

## License

0BSD — see [LICENSE](LICENSE).
