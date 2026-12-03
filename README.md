# THE DAY IN FULL — Thursday 3 December 2026

Entry for make.fun `news-image-20261203`: one 1024×1024 image summing up the
world news of Thursday 3 December 2026.

- 33 auditable stories: 3 illustrated leads + 10 illustrated tier-2 cards
  (numbered 1–13, map pins match card numbers) + 20 numbered briefs (14–33).
- UTC timeline strip, day-in-numbers strip, verification tag + named source on
  every drawn card, DATE CHECK strip for excluded older stories, HOW SURE legend.
- Scenes are drawn illustrations, not photographs.

## Run

`main.py` (Python 3, standard library only) copies the pre-rendered
`entry.png` held in this repository to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`). Both runs write identical bytes.

`render.py` (Pillow + bundled Liberation fonts in `fonts/`) regenerates
`entry.png` offline.

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).
