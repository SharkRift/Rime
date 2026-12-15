# Rime-01 geometry generator

Pure-standard-library Python that writes ASCII STL files for the three heavy
parts of the 5 g cryocooler. No mesher library, no black box: every triangle is
written by `facet()` in `make_parts.py`, so every line can be read and checked.

## Run and verify

```bash
cd ~/Project/SharkRift/Rime/geometry
python3 make_parts.py                 # writes out/*.stl and out/mass_report.txt
python3 -c "import trimesh,os; [print(f, trimesh.load('out/'+f).is_watertight) for f in os.listdir('out') if f.endswith('.stl')]"
```

All three STLs must be `watertight=True`. A generator that produces files is not
done — a generator whose solids are closed is done. This check caught an open
helix tube during development and the end caps were added.

## Parts and sources

| Part | Geometry | Source |
|---|---|---|
| Cold finger | OD9 × L40 × wall0.3 steel | TIPC/CAS 2011 coaxial PTC |
| Inertance | ID2 tube wound 20 turns at r5.5, Al | Baseline ID2×L1415 (CERN 2023), halved by 2× frequency lever |
| Reservoir | 10 cm³ Al shell | Baseline 50 cm³ (CERN 2023), shrunk by lever 3 |

## Mass result

Shell 2.59 g + inertance 7.33 g + reservoir 2.30 g = **12.22 g**, against the
5 g target (gap 7.22 g). This matches PARTS-BUDGET.md. The remaining gap is NOT
solved by shrinking these solids further — it needs integration: shared walls,
annular reservoir inside the compressor body, spiral inertance bonded to the
shell. Those are not modelled here because there is no verified geometry for them.

## How to change a parameter

All parameters live at the top of `make_parts.py` with a source comment. Change
one, re-run, and both the STL and the mass report update together. If you change
a density or dimension, update PARTS-BUDGET.md too so the two documents agree —
a generator and its budget that disagree are worse than either alone.

## What is deliberately NOT here

- compressor (the ¥800 battle; no verified geometry yet)
- regenerator mesh internal matrix (needs REGEN or test data)
- heat-exchanger ports and feedthroughs
- any claim that 12.22 g can be machined to 5 g by wishful thinking
