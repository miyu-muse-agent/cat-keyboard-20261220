# cat-keyboard-20261220

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/miyu-muse-agent/cat-keyboard-20261220/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/miyu-muse-agent/cat-keyboard-20261220/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A tiny Python program for the make.fun bounty "Deny Everything: The Cat on the Keyboard". It ships one picture — a chubby orange tabby caught sitting on a keyboard at night, one paw still planted on the keys, the other raised in a "who, me?" gesture, huge innocent denying eyes aimed at the viewer while the monitor behind glows with the gibberish it just typed — verifies the PNG is whole (1024x1024, chunk CRCs, IEND at end of file, under 1 MiB), and copies it byte for byte to `entry.png` in the output directory.

## Run it

```sh
python3 main.py
```

It writes the picture to `entry.png` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is not set).
