# Robot Baking Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/xantuyz/robot-baking-bread-01/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/xantuyz/robot-baking-bread-01/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

One square image: a tiny, earnest kitchen robot, dusted head to toe in
flour, proudly holding up a hilariously lopsided sourdough loaf like a
trophy. The loaf is far too big for it, one side risen much higher than
the other, its little chef hat squashed underneath — and the robot could
not be prouder.

`entry.png` is the finished 1024x1024 image, rendered at build time.
`main.py` is a stdlib-only entry point that copies it to the output
directory and verifies the copy (PNG signature, exact dimensions,
1 MiB size gate, SHA-256 match).

## Run

```sh
python3 main.py /output
# or
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# with neither, it writes to /output/entry.png
```

No dependencies, no network.
