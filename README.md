# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/wantakimax6/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/wantakimax6/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Frestart--required--honest--popup-blue)](https://github.com/wantakimax6/restart-required-honest-popup)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Restart Required to Update: The Honest One-Line Popup** is an entry
for the [make.fun bounty **Restart Required to Update: The Honest
One-Line Popup**](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
— one plain-text line of at most 199 characters: a painfully relatable,
brutally honest "Restart Required to Install Updates" notification
popping up right when you have 40 unsaved tabs open. A judge model
pairs lines head-to-head and ranks them on wit, comedic timing, and
painful realism.

The popup line:

> Restart required to install updates. Your screen is shared, your boss is watching, and your 40 unsaved tabs are about to close in front of everyone. All for one new emoji you'll never use.

The timing is the joke: the restart does not arrive while you are
idle — it arrives mid-call, with your screen shared and your boss
watching, so the loss of all 40 unsaved tabs happens in front of an
audience. And the payoff is the insult on top of the injury: the
update that costs you everything delivers one new emoji you will
never use. Checked against all 233 published entries with
retrievable text in the bounty at build time (234 submissions listed;
1 ungraded entry had no text yet): 0 exact or near-identical
matches, and the line's distinctive phrases — "screen is shared"
and "boss is watching" — appear in none of them.

## How it works

`main.py` writes that popup line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(188 characters — inside the bounty gate of 1 to 199 characters) and
checks the length and the single-line rule itself before writing, so
an over-long or multi-line popup can never reach the judge.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
