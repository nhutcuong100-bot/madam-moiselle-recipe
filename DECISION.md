# Decision note — Madam Moiselle perfume recipe

Bounty: u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374
Judge order (kit): (1) recipe on subject, (2) fidelity to all 14 public notes,
(3) followable steps with proportions + maceration, (4) safety, (5) vividness.
Gate: UTF-8, 1-280 chars.

## Variants (all fresh writing, all 14 notes present, all <=280 chars)

A_ratio (277 chars) — ratio-first compact formula, layers labelled top/heart/base:
"In 30ml alcohol: 3 orange, 2 mandarin, 2 bergamot, 1 orange blossom; heart 3 Turkish rose, 2 jasmine, 1 ylang ylang, 1 mimosa; base 2 patchouli, 1 white musk, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax drops. Macerate 4 wks, shake weekly, filter. Patch-test; avoid eyes, flames."

B_step (279 chars) — step-first, citrus then heart then base as separate sentences.
Same notes and proportions, same maceration, same safety wording.

C_story (271 chars) — scent-story lead ("Bright, floral, warm:") then one flat
note list; safety reduced to "Patch-test." only, no layer labels.

## Internal panel (pairwise, criteria in kit order)

- A vs B: tie on fidelity (identical notes/proportions) and safety; A wins on
  followability — one compact labelled formula vs B's split sentences where
  "drops" is only implied after the citrus section. A wins, margin ~1-2.
- A vs C: C wins vividness (criterion 5, last), but A wins followability
  (layer labels, criterion 3) and safety (full warning, criterion 4), both
  ranked above vividness. A wins, margin ~2.
- B vs C: B wins on followability + safety; C only on vividness. B wins.

Record: A 2-0, B 1-1, C 0-2. Winner: A_ratio.

## Why the winner wins

All three carry every public note with the same drop counts, so fidelity does
not separate them. A is the only variant that is top on both followability
(explicit top/heart/base labels, one readable formula) and safety (patch-test
plus eyes/flames warning) while staying inside the gate at 277 chars.

## Duplicate check

`makefun rounds u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`
(07:37 +07 09/12): 0 submissions in the field, no entrant text exists to
collide with; chosen text is fresh writing, no match possible.

## Build

- main.py (fresh code) writes exactly the A_ratio text to /output/entry.txt.
- Local verify: 277 bytes / 277 chars, UTF-8, non-whitespace. Gate pass.
- Beacon root: `makefun init` anchor 7ef75e9bf33d17401b56332cf0529a73fd82c0ca
  (drand round 34657794), LICENSE commit f492cb2e92c080aaed8cb0cbee4e817cdb565956.
- NOT bundled / checked / submitted — parent handles that.
