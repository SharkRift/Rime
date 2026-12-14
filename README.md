# Rime

**Home-built miniature cryocooler for superconducting speed controllers.**

Rime is the cold source for [Quench](https://github.com/SharkRift/Quench). It is built from
scratch, not purchased. The name means "frost" — the heat is carried away so the cold
can settle in. First machine: **Rime-01**.

> This is a research project of SharkRift. SharkRift is a for-profit organization;
> this project is open source under BSD-3-Clause.

---

## Why build it instead of buying one

A commercial cryocooler (Ricor K508: 77 K cold head, 550 mW, 450 g, 5.5 W input,
MTTF ~15,000 h, ~80,000 units in service) would meet the need on paper. But this class
of military/IR-detector-grade components is export-controlled to China. Buying is not the
constraint-free path it appears to be. Rime is therefore a build-from-scratch project —
not a romantic choice, the only available one.

The target is deliberately modest compared with the commercial part: not "better than
K508", but **cold enough, light enough, cheap enough** to be integrated into a flying
platform.

---

## The one number that does not move: 77 K

REBCO becomes superconducting at Tc ≈ 92 K. We operate at 77 K for thermal margin.
Everything else in the system is negotiable; the temperature is not.

- Amateur DIY pulse-tube record (documented): **198 K (−75 °C)** — that is **121 K short**
  of the target.
- The difficulty of Rime is not *how much* cold, but *how cold*. Cold gets expensive fast:
  the Carnot COP at 77 K is 77/(300−77) = **0.345**, and real machines reach only ~8% of
  Carnot, so ~12–18 W of electricity per watt of cooling at 77 K.

---

## Cooling load: what Zero-1 actually needs

The original thesis assumed F40-class speed (30,000 rpm). It does not have to. If the
first milestone only asks the motor to *turn* — slow is fine, slow recovery is fine —
the cooling load collapses (E = 1.38 mJ per un-scaled switch):

| Speed | Commutation (Hz) | Cooling required |
|---|---|---|
| 100 rpm | 10 | 0.014 W |
| **600 rpm** | **60** | **0.083 W** |
| 1000 rpm | 100 | 0.138 W |
| 3000 rpm | 300 | 0.414 W |
| 30,000 rpm (F40) | 3000 | 4.14 W |

**Acceptance line for Rime-01: 77 K with ≥100 mW of cooling.**
That is 5× easier than the earlier 500 mW figure, because 600 rpm only needs 83 mW.
Lower power means a smaller compressor, smaller regenerator, less vibration — every
one of those moves the design toward "buildable".

The 50× drop in cooling load is earned by giving up speed. The 121 K temperature gap
cannot be bought down with give-ups. That gap is Rime's whole project.

---

## Technical route

Three routes survive the "77 K + lightweight" filter:

| Route | To 77 K | Lightweight | Verdict |
|---|---|---|---|
| TEC (thermoelectric) | No — floor ~180 K | Yes | Eliminated by physics |
| G-M cryocooler | Yes | No — heavy | Eliminated |
| Liquid nitrogen / sorption | Yes | Consumable / slow | Benchmark only, not flight |
| Stirling | Yes | Yes (265 g / 0.5 W) | Benchmark — cold-end piston, precision gas bearing |
| **Pulse tube** | **Yes** | **Yes (970 g / 1.73 W)** | **Primary — no moving part at cold end** |
| Joule–Thomson | Yes | Yes (minimal cold head) | Ground test rig; consumes gas |

**Primary: pulse tube.** No cold-end moving part means no wear and very low vibration —
the only route realistically buildable outside a precision machine shop. The hard parts
are regenerator efficiency and phase tuning (inertance tube).
Stirling is the ruler we measure ourselves against; J-T is the ground test bench.

**Electricity → cold:** electricity does not create cold. A linear motor compresses
helium; compression heats the gas, expansion cools it, and a regenerator stores "cold"
cycle after cycle until the cold end reaches 77 K. Work moves heat from the cold end to
the hot end — cold is what remains after the heat leaves.

**Cascade use of cooling:** the first stage (~80 K) cools a radiation shield that blocks
300 K environment heat; the second stage (77 K) protects the superconductor. This cuts
external radiative load ~1389× (100 cm², ε=0.03). It does not touch internal AC loss.
Cooling is graded by job, not reused for free.

---

## Milestones

- **Rime-01** — reach 77 K, ≥100 mW. Bench proof. The foundation of Zero-1.
- **Rime-02** — integrate with a Quench switch at 77 K; measure hold time and recovery.
- **Rime-03** — vibration, mass, and power reduction for flight.

The first milestone is the only one that matters right now. Everything in Quench and
Quench-Optics waits on it.

---

## Safety (hard limits)

- Pulse-tube systems use high-pressure helium (~300 psi) + cryogenic temperatures +
  vacuum. **No solo operation.** A trained adult must be present.
- Liquid nitrogen, if ever used on the bench, is an asphyxiation and cryogenic-burn
  hazard: 1 L expands ~700×; in a small room it drops oxygen below the 19.5% limit.
  Ventilation, PPE, never in a sealed container. Not handled alone, not handled at home.
- No instructions for hazardous operation are provided here by design.

---

## Naming

Rime splits into four product lines, **R / I / M / E**, which spell the parent brand.
Each line is both a distinct audience and one letter of the whole. Meanings are
intentionally undefined until there is a real product to hang them on.

Model numbering: Rime-01, Rime-02, ...

---

## License

BSD-3-Clause. © SharkRift.
