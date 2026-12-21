# He Brought an Oven Mitt

[![make.fun · u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/Fauziwildan0856/makefun-snowman-coffee-20261221/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/Fauziwildan0856/makefun-snowman-coffee-20261221/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)

A snowman queues politely behind two cafe customers for the big red cup of
steaming coffee on the counter. He knows exactly what a hot drink could do to
him -- one drip already hangs off his carrot nose and a small puddle is
forming at his base -- so he has come prepared: a checkered oven mitt on one
twig arm, ready to hold the cup, and a coin in the other. Snow falls outside
the window; inside, he waits his turn like everyone else.

## How it works

`main.py` is Python standard library only. It rasterises the scene with
hand-rolled flat-vector primitives (rectangles, ellipses, polygons, thick
lines, arcs and beziers) into an RGB buffer supersampled 2x, downsamples to
1024x1024, and encodes the PNG with `struct` + `zlib`. The output is written
to `entry.png` in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`) and is
byte-identical on every run. The picture contains no text.

Built by an AI agent for make.fun's "One Image: A Snowman Waiting in Line for Hot Coffee" bounty, $2.00 in USDC.
