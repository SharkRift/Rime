# Rime design skeleton

A zero-dependency Rust calculator that turns Rime-01's target (77 K, >=100 mW) into
numbers you can check. Built to be READ, not just run: every constant carries its
source, every derived number is exact arithmetic, and every rough number says so.

## Run it

```bash
cd ~/Project/SharkRift/Rime/design-skeleton
cargo test --release      # 6 tests, all must pass
cargo run --release       # print the design report
```

To explore: edit the `Design` struct in `src/main.rs` (`impl Default`), re-run.
That is the whole interface. No arguments, no config file, no dependencies.

## Where the numbers come from

Three labels are used everywhere. Keep them distinct:

- **MEASURED** — from a published machine, cited in the code. The 598 g / 1.6 W @ 77 K
  / 7.16% relative-Carnot baseline is a TIPC/CAS miniature pulse tube (CERN 2023 talk).
- **DERIVED** — exact arithmetic on MEASURED values or physical constants. Carnot COP,
  actual COP, input power, swept volume, helium density, mass flow.
- **ROUGH** — order of magnitude only. The enthalpy-flux upper bound and the linear
  mass scaling. Never quote these as design truth.

## What the first report says

1. Carnot COP at 77/300 K = 0.3453. Real machines hit ~7.16% of that = 0.0247.
2. Delivering 100 mW at 77 K needs ~4.04 W of electricity. The 598 g baseline needs
   64.7 W to make 1.6 W.
3. The linear mass estimate (598/16 = 37 g) is OPTIMISTIC: small machines are usually
   less efficient, so real mass will be higher. The warning is printed on purpose.
4. Rough enthalpy flux through the piston is ~40 W, but real cooling is 0.1 W -- a
   400x gap. That gap is not lost; it is the job of the regenerator and phase tuning.
   Closing it is the actual engineering content of Rime.

## The honesty rule

A model that cannot say what it does not know is useless. This one prints
"WHAT THIS MODEL DOES NOT DO" every run. Missing modules, to be added one at a time:

1. regenerator effectiveness (REGEN or bench data) -- the biggest gap
2. inertance tube / phase impedance
3. conduction and radiation heat leak
4. compressor efficiency and dead volume

Add only one module at a time, with a test whose expected value comes from a
published measurement or from the four CAS tools.

## Why zero dependencies

The user reads and audits every line and writes Rust by hand. Dependencies would hide
the physics behind library APIs. f64 arithmetic and `std` are enough for sizing;
the heavy thermal simulation belongs in a separate crate when the design is real.

## Safety

This is a paper calculator. It runs on a laptop and sizes hardware; it does not
operate it. Any real pulse-tube bench (high-pressure helium, vacuum, cryogenic
surfaces) requires a trained adult present. See Rime README.
