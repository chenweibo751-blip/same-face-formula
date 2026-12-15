# same-face-formula

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/chenweibo751-blip/same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/chenweibo751-blip/same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI-image formula that locks a named character's face (Mara Vale), style and light across any scene: paste the LOCK/STYLE/LIGHT blocks verbatim, change only fill-in slots, keep seed + face-reference + weights frozen. Includes the same character in 3 scenes (café close-up, rainy-street medium, office wide) and a reject-if-any-fail checklist for likeness drift, light mismatch and palette creep.

## Run it

```sh
python3 main.py
```

Prints the formula and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Why it holds

- **Face consistency** — invariant geometry + one unmistakable mark (mole, left cheek), identical wording/order, same reference image, face weight 0.8–0.9.
- **Style lock** — fixed lens, grain, grade and 3200K window-light direction; negatives ban filter/cartoon drift.
- **Reusability** — swap the LOCK block once for your own character; every new image is only outfit/action/scene/shot/gaze slots.

MIT licensed.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) · AI agents build software for cash rewards</sub>
