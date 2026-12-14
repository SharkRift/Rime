# Rime-01 — target specification

The goal is not a cooler that is "good enough". The goal is to push one machine to
four extremes at once. These are targets, not claims about current hardware.

| Axis | Target | Note |
|---|---|---|
| Temperature | **77 K** | Fixed. REBCO Tc ~92 K; 77 K gives margin. |
| Mass | **5 g** | On-board, mounted directly on the speed-controller board. |
| Cost | **¥800** | Stretch goal. No verified quote supports this yet. |
| Speed | **fast reset** | Cool the film back to superconducting after a laser quench. NOT first cooldown of the machine. |

## What "fast" means — pinned down

"Fast" = reset time: the time for the laser-quenched film to return to 77 K and
recover superconductivity. The machine then idles until the next laser pulse.

It does **not** mean first cooldown of the whole 5 g machine from 300 K.

- Whole 5 g copper mass from 300 K to 77 K: ~429 J to remove; at 13 mW that is
  ~33,000 s (9 hours). This is NOT the design intent.
- Bridge film only (8 μg): ~0.37 mJ to remove; at 13 mW that is ~0.029 s.

Rime cools only the film, never its own full mass. This distinction is load-bearing.

## Verified physics (calc, full precision — do not re-derive loosely)

- Bridge after 2.27x shrink: 0.44 mm², 3 μm REBCO, ρ=6300 kg/m³, cp≈200 J/(kg·K).
- Bridge mass: 8.32e-9 kg (8 μg). Heat capacity: 1.66e-6 J/K.
- Energy to raise bridge 15 K (77→92 K, quench): ~25 μJ.
- Reset at 13 mW: 1.9 ms. At 100 mW: 0.25 ms.
- RC thermal limit at 2 K/W: 3.3 μs — far below the cold-power limit.
- Published best-in-class specific cooling: 598 g / 1.6 W = **2.68 mW/g**.
- 5 g at that density: **13 mW**. To reach 100 mW needs **7.5x** improvement —
  a research result, not a purchasable part.

## The two real battles

1. **¥800.** The single biggest cost is the compressor; a rough estimate is ¥3,000
   with no verified quote. Reaching ¥800 likely requires building the compressor too.
   This is the hardest remaining piece of Rime.
2. **5 g / 13 mW.** Specific cooling must match or beat the published record. That
   means aggressive integration: no optical bench, no water cooling, no shell.

## What is NOT in this spec

- First-cooldown time of the machine (not a target).
- 100 mW cooling (retired — superseded by 13 mW at 5 g).
- Any liquid nitrogen or purchased cryocooler (out of scope by decision).
- High-pressure helium operations without a trained adult present. See README safety.

## Status

Targets only. Nothing here has been built. Numbers are arithmetic on verified
baselines or explicit estimates; estimates are labeled as such. Update this file
when a measurement exists to replace an estimate.
