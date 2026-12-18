# Your Pillow Texts You at Midnight

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/vivcupu21/pillow-text-midnight-20261218/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/vivcupu21/pillow-text-midnight-20261218/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme)

A tiny Python program that writes one short midnight text from a pillow to
`entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output`).

Run it with:

```sh
python3 -P -s main.py
```

The line itself lives in `entry.txt`; `main.py` validates it against the
bounty gate (UTF-8, 1–140 characters, not only whitespace) and copies it
byte for byte. Standard library only, no network.
