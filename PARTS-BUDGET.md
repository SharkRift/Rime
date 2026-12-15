# Rime-01 — mass budget: can 5 g actually hold?

This document answers one question: **where does the mass go**, and what has to
change for a 5 g cryocooler to be physically possible. All numbers are arithmetic
on published baselines; every assumption is labeled.

## The surprising finding

Published coaxial cold finger (TIPC/CAS 2011): OD 9 mm, length 40 mm, **250 g**,
no-load 46.4 K, 2.1 W @ 80 K, cooldown 300→80 K in 2 min.

But a thin-wall steel shell of that size (OD 9 mm, wall 0.3 mm, L 40 mm) is only
**2.6 g**. So the cold finger itself is small — the other ~230 g lives in the
*peripherals*: inertance tube, reservoir, lines, fittings. **5 g is not about
shrinking the cold finger. It is about deleting the peripherals.**

## Mass breakdown of the peripherals (published baseline geometry)

| Part | Geometry | Material | Mass | Note |
|---|---|---|---|---|
| Cold finger shell | OD9 × L40 × wall0.3 | steel | **2.6 g** | fits 5 g easily |
| Inertance tube | ID2 × L1415 × wall0.5 | steel | **43.9 g** | the real enemy |
| Reservoir | 50 cm³ sphere, wall0.5 | steel | **26.5 g** | second enemy |
| Helium charge | 50 cm³ @ 4 MPa, 300 K | He | 0.0013 g | irrelevant |
| **Total of the three** | | | **73 g** | 14.6× the 5 g budget |

## Three cuts that change the picture

Each cut is a real engineering lever, not wishful thinking:

1. **Aluminum instead of steel** (ρ 2.7 vs 7.9): free ~3× mass reduction.
2. **Double the frequency** (120→240 Hz): inertance length roughly halves
   (1415→708 mm). Higher frequency shrinks all acoustic parts — this is the
   published route to lightweight PTCs (152 Hz / 260 g machines exist).
3. **Shrink reservoir** 50→10 cm³: reservoir mass scales with volume at fixed
   wall thickness.

| Configuration | Inertance | Reservoir | Cold finger | **Total** |
|---|---|---|---|---|
| Baseline steel | 43.9 g | 26.5 g | 2.6 g | 73 g |
| All aluminum | 15.0 g | 9.1 g | 2.6 g | 26.7 g |
| Al + 2× freq + 10 cm³ reservoir | 7.5 g | 1.8 g | 2.6 g | **11.9 g** |

## The last 7 g

11.9 g is not 5 g. Closing the remaining gap needs integration, not new physics:

- wind the inertance tube into a flat spiral bonded to the shell (no separate
  support mass)
- make the reservoir an annular cavity in the compressor body (shared wall)
- share walls between cold finger and regenerator (coaxial design already does this)

None of these are verified. They are the concrete tasks that turn 11.9 g into ~5 g.

## What does NOT work

- Scaling the whole 598 g machine linearly: peripherals do not scale with mass.
- Keeping steel: one inertance tube alone eats 44 g.
- Assuming 100 mW cooling at 5 g: needs 7.5× published specific power. The target
  is 13 mW at 5 g (see SPEC.md).

## Calc note

`calc` mis-parses `^(1/3)` — it returned 0.027 for `(5/250)^(1/3)` instead of the
correct **0.2714** (verified with Python). Use decimal roots or cross-check with
Python for fractional exponents. This is recorded as an audit rule.
