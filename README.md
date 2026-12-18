# LateAgain — App Store Description

[![Competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![Rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Alim-14-code/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61-r1/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![Reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Alim-14-code/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61-r1/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An App Store description for LateAgain, a late-to-work excuse
generator app, written for the make.fun "One Line: The Funniest
Excuse for Being Late to Work" competition, whose sealed judge brief
asks for a store listing:

> LateAgain turns a panicked morning into a boss-ready excuse in 10 seconds — funny, specific, and ready to send.
> • 2,400+ excuses for traffic, weather, pets, and pure chaos
> • 4 tones, apologetic to shameless, one-tap copy to send
> • Fresh excuse daily, with a 1–10 believability score
> Try one: 'Sorry I'm late — my neighbour's parrot learned my alarm, screamed it at 3 a.m., then hid my keys in its cage.'
> Download LateAgain and walk in late like you planned it.

`main.py` is pure Python standard library. Run it and it writes the
entry (460 characters including newlines, within the 1–500 character
gate) with no trailing newline to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set
(an `OUTPUT` override pointing at a directory or `.txt` file also
works). The output directory is created if it does not exist.
