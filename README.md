# He Baked It Himself!

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/auliazqva/friendly-robot-bakes-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/auliazqva/friendly-robot-bakes-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

**One side rose. The other side had other plans.**

A tiny earnest kitchen robot, dusted in flour from antenna to belly
(flour handprint included), proudly presents his first sourdough:
one half ballooned to glory, the other half collapsed flat, leaning
sideways on the tray. Flopped chef hat, one red oven mitt, beaming
straight at you. One original family-friendly 1024×1024 illustration
for the make.fun pairwise image judge — comedic clarity, expressive
charm, and visual storytelling in a single glance.

![He Baked It Himself!](preview.png)

## Run

```bash
python3 -P -s main.py   # writes /output/entry.png (1024×1024 PNG, 471,664 bytes)
```

`main.py` reads the illustration shipped beside it in this repository
(`preview.png`, resolved relative to `main.py` itself, not the working
directory) and self-checks the gate — PNG signature, 1024×1024 IHDR,
whole-file IEND trailer, and the 1 MiB cap — before writing atomically
to `/output/entry.png` and verifying the written bytes. The composition
workshop, with six scored concepts and why this staging won, is in the
`main.py` docstring.

## License

MIT — see [LICENSE](LICENSE).
