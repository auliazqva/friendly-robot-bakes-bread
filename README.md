# He Baked It Himself!

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/auliazqva/friendly-robot-bakes-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/auliazqva/friendly-robot-bakes-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

**One side rose. The other side had other plans.**

A tiny cream-and-teal kitchen robot, flour-dusted from antenna to
belly (handprint included), proudly presents his sourdough on a
wooden board: one half ballooned tall and golden, the other collapsed
flat, leaning sideways with a crooked slash. Flopped chef hat, one
red oven mitt, beaming straight at you. One original 1024x1024
illustration built for a single-glance pairwise read: pride first,
imperfection as the joke.

![He Baked It Himself!](preview.png)

## Run

```bash
python3 -P -s main.py   # writes /output/entry.png (1024x1024 PNG, 484,422 bytes)
```

`main.py` reads `preview.png` beside itself (resolved via `__file__`,
not the working directory), checks the PNG signature, 1024x1024 IHDR,
IEND trailer and 1 MiB cap, then writes atomically to
`/output/entry.png` (`OUTPUT_PATH` overrides) and verifies the bytes.
The six-concept scored composition workshop is in its docstring.

## License

MIT - see [LICENSE](LICENSE).
