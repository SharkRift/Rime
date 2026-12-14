# Quench program — roadmap and design decisions

*Cross-repository reference. Mirrored in Quench and Quench-Optics.*

---

## Three projects, one system

| Project | Role | Built? |
|---|---|---|
| **Rime** | Home-built cryocooler, 77 K cold source | Build from scratch — the foundation |
| **Quench** | Superconducting speed controller (thin-film switches) | Build from scratch |
| **Quench-Optics** | Laser trigger + fiber routing | Build from scratch |
| Cinnabar | Skia fork, rendering engine (separate lineage) | Already underway |

The relationship: **Rime cools Quench's switches; Quench-Optics triggers them.**
Together they form one fixed-side module — a superconducting speed controller — that
drives an ordinary motor.

---

## Zero-1: the only active milestone

> **Make a motor turn. 600 rpm class is acceptable. Slow recovery is acceptable.**

Derived acceptance lines:

- **Rime-01:** 77 K, ≥100 mW cooling. (600 rpm needs 83 mW; the earlier 500 mW target
  was for full speed and is retired.)
- **Quench:** one film repeatedly quenches and resets.
- **Optics:** one laser, one fiber, one spot. No splitter, no AOD.

Everything else — 12 switches, AOD routing, Q-series products — is explicitly out of
scope until Zero-1 passes.

---

## The chain of reasoning that produced Zero-1

1. Original goal: beat F40 (30,000 rpm). Cooling load 4.14 W, cold source too heavy.
2. Concede speed: at 600 rpm the load is 83 mW — **50× lower**.
3. But temperature does not scale: still need 77 K; amateur DIY record is 198 K,
   **121 K short**. This is the real project.
4. Give up the idea of buying a cooler: K508-class hardware is export-controlled.
5. Give up Q-switching: a 905 nm pulsed diode at ¥1,300 delivers 0.0375 mJ with pure
   electrical drive; shrink the bridge 2.27× and it works with 108 A capacity.
6. Reject the fiber splitter (energy ÷12 kills current capacity); route instead with
   an AOD — but defer it, since 12 switches do not exist yet.

Result: a hard problem became a buildable one by giving up speed, not by giving up
physics.

---

## Naming systems (user-defined, do not redesign)

**Quench** — six product lines Q / U / E / N / C / H spell the parent brand. Each line
targets a different audience; definitions pending. Development path:
Alpha Zero → Alpha X → Beta Zero → Beta X → Zero RC → Zero release prototype → Q1
→ Q series (Q1, Q2, ...). Q1 is the first product. The matrix also includes traditional
(non-superconducting) motors — not every line is a superconducting machine.

**Rime** — four lines R / I / M / E spell the parent brand. First machine: Rime-01.

**Cinnabar** — red, the Skia fork. Quench = quench, Rime = frost: one injects heat,
one removes it. The switch is the pair.

---

## Ownership and licensing

- Organization: **SharkRift** (user is owner; Nutmeg is a member).
- SharkRift is **for-profit**, but these research projects are **open source,
  BSD-3-Clause**.
- War-product variants are redesigned separately under the same principle —
  same physics, different product; open-source and controlled product lines stay
  legally separate.

---

## Verified external facts (do not re-derive)

- REBCO Tc ≈ 92 K; operate at 77 K. Jc collapses near Tc as (1−T/Tc)²: at 90 K a tape
  carrying ~246 A at 77 K carries ~17 A. Do not chase higher temperature to save cooling.
- K508: 77 K cold head, 550 mW, 450 g, 5.5 W input, MTTF ~15,000 h, ~80,000 in service.
  K562S cold head is 95–110 K — **above** REBCO Tc; wrong part.
- Amateur DIY pulse-tube best: 198 K (−75 °C).
- F40 Pro IV: 1950 KV (4–6S, 65 mΩ, 42 A peak, 1012 W, 30.8 g) and 2400 KV (4S,
  45 mΩ, 42.9 A, 666 W, 30.6 g). No-load at 6S nominal: 43,290 rpm. Real copper loss
  42² × 0.065 = **114.66 W** — an earlier 1000 W figure was an estimate and is retired.
- 5 mW continuous laser on the bridge raises temperature only 0.01 K at 2 K/W,
  versus 15 K needed — 1,500× short. Continuous low-power lasers cannot quench.
- Single 650 nm photon = 1.91 eV; 0.085 mJ ≈ 2.78×10¹⁴ photons.
- 1064 nm invisible light causes permanent retinal damage without pain. Eyewear,
  enclosure, and a trained adult are mandatory for any optical bench work.
