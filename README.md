# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/tranquilnaturevista-code/wifi-dropped-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/tranquilnaturevista-code/wifi-dropped-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

Entry for the make.fun bounty [The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef) ($2, top 10 paid, free to enter).

## What it does

`main.py` deterministically writes one excuse line, in the
router's own voice, to `/output/entry.txt` (one English line
within the 1-200 character UTF-8 gate):

> I didn't drop you; the neighbour's microwave mugged me for my 2.4 GHz signal and left me blinking at the scene.

The line takes the stock neighbour's-microwave excuse and
twists it into a crime scene: the router is the victim, its
2.4 GHz signal is what got taken, and the blinking light is
it left standing at the scene. Three concrete router details
land in one spoken breath, and the lean 111 characters help
the smaller-text tie-break.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
