#!/usr/bin/env python3
"""Generate ASCII STL parts for Rime-01 (5 g target).

Zero dependencies: pure Python standard library, writes ASCII STL triangle by
triangle. Every parameter is at the top with its source. No black-box mesher.

Run:  python3 make_parts.py
Out:  out/cold_finger.stl, out/inertance.stl, out/reservoir.stl, out/mass_report.txt

Units: millimetres. STL is a bag of triangles; each facet has a normal and 3
vertices. We build cylinders and helices from analytic triangles.
"""

import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# ---------------------------------------------------------------------------
# PARAMETERS — every number has a source. Change here only.
# ---------------------------------------------------------------------------
# Cold finger: coaxial PTC from TIPC/CAS 2011 (OD 9 mm, L 40 mm).
CF_OUTER_R = 4.5          # mm, published OD 9 mm
CF_WALL = 0.3             # mm, thin-wall steel assumption (gives 2.6 g shell)
CF_LEN = 40.0             # mm, published length
CF_STEEL_DENSITY = 7.9    # g/cm^3

# Inertance tube: published ID2 x L1415 mm; frequency doubled 120->240 Hz so
# length roughly halves to 708 mm. Wound as a helix around the cold finger.
IT_INNER_R = 1.0          # mm, published ID 2 mm
IT_WALL = 0.5             # mm, assumption
IT_LEN_TARGET = 708.0     # mm, 1415/2 from frequency-doubling lever
IT_WIND_R = 5.5           # mm, helix mean radius outside the 4.5 mm finger
IT_PITCH = 1.0            # mm per turn
IT_AL_DENSITY = 2.7       # g/cm^3 (aluminium lever applied in PARTS-BUDGET.md)
IT_TURNS = 20             # winds to lay; 20 turns * 2*pi*5.5 = 691 mm ~ target

# Reservoir: 50 cm^3 baseline shrunk to 10 cm^3 (lever 3). Annular cavity in
# compressor body in the real design; here drawn as a small cylinder shell.
RES_VOLUME_CM3 = 10.0     # cm^3, shrunk from published 50 cm^3
RES_AL_DENSITY = 2.7      # g/cm^3 (aluminium lever)
RES_INNER_R = 12.0        # mm, chosen to hold 10 cm^3 with reasonable height
RES_WALL = 0.5            # mm
RES_HEIGHT = RES_VOLUME_CM3 * 1000.0 / (math.pi * RES_INNER_R ** 2)  # mm

# ---------------------------------------------------------------------------
# STL writing — one facet = normal + 3 vertices, plain text.
# ---------------------------------------------------------------------------
def facet(nx, ny, nz, a, b, c):
    return (
        f"facet normal {nx:.6e} {ny:.6e} {nz:.6e}\n"
        "  outer loop\n"
        f"    vertex {a[0]:.6e} {a[1]:.6e} {a[2]:.6e}\n"
        f"    vertex {b[0]:.6e} {b[1]:.6e} {b[2]:.6e}\n"
        f"    vertex {c[0]:.6e} {c[1]:.6e} {c[2]:.6e}\n"
        "  endloop\nendfacet\n"
    )


def write_stl(path, triangles):
    with open(path, "w") as f:
        f.write(f"solid {os.path.basename(path)}\n")
        for tri in triangles:
            f.write(tri)
        f.write(f"endsolid {os.path.basename(path)}\n")


def tube_triangles(r_outer, r_inner, length, segments=24):
    """Hollow cylinder along Z, closed at both annular ends."""
    tris = []
    for i in range(segments):
        a0 = 2 * math.pi * i / segments
        a1 = 2 * math.pi * (i + 1) / segments
        o0 = (r_outer * math.cos(a0), r_outer * math.sin(a0), 0)
        o1 = (r_outer * math.cos(a1), r_outer * math.sin(a1), 0)
        i0 = (r_inner * math.cos(a0), r_inner * math.sin(a0), 0)
        i1 = (r_inner * math.cos(a1), r_inner * math.sin(a1), 0)
        o0t = (o0[0], o0[1], length)
        o1t = (o1[0], o1[1], length)
        i0t = (i0[0], i0[1], length)
        i1t = (i1[0], i1[1], length)
        # outer wall
        tris.append(facet(*cross_normal(o0, o1, o1t), o0, o1, o1t))
        tris.append(facet(*cross_normal(o0, o1t, o0t), o0, o1t, o0t))
        # inner wall (reversed winding)
        tris.append(facet(*cross_normal(i0, i1t, i1), i0, i1t, i1))
        tris.append(facet(*cross_normal(i0, i0t, i1t), i0, i0t, i1t))
        # bottom annulus
        tris.append(facet(0, 0, -1, o0, i0, i1))
        tris.append(facet(0, 0, -1, o0, i1, o1))
        # top annulus
        tris.append(facet(0, 0, 1, o0t, o1t, i1t))
        tris.append(facet(0, 0, 1, o0t, i1t, i0t))
    return tris


def cross_normal(a, b, c):
    """Normalised cross product of (b-a) x (c-a)."""
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    n = (u[1] * v[2] - u[2] * v[1],
         u[2] * v[0] - u[0] * v[2],
         u[0] * v[1] - u[1] * v[0])
    mag = math.sqrt(sum(x * x for x in n)) or 1.0
    return (n[0] / mag, n[1] / mag, n[2] / mag)


def helix_triangles(inner_r, outer_r, wind_r, pitch, turns, steps_per_turn=16):
    """Tube swept along a helix, approximated by ring cross-sections."""
    tris = []
    n = int(turns * steps_per_turn)
    tube_r = outer_r  # visual outer radius of the wound tube
    rings = []
    for k in range(n + 1):
        t = k / steps_per_turn
        ang = 2 * math.pi * t
        z = pitch * t
        cx = wind_r * math.cos(ang)
        cy = wind_r * math.sin(ang)
        # tangent direction for ring plane
        dx = -wind_r * 2 * math.pi * math.sin(ang)
        dy = wind_r * 2 * math.pi * math.cos(ang)
        dz = pitch * 2 * math.pi
        tm = math.sqrt(dx * dx + dy * dy + dz * dz)
        tvec = (dx / tm, dy / tm, dz / tm)
        # two perpendiculars to tangent
        ref = (0, 0, 1) if abs(tvec[2]) < 0.9 else (1, 0, 0)
        u = (tvec[1] * ref[2] - tvec[2] * ref[1],
             tvec[2] * ref[0] - tvec[0] * ref[2],
             tvec[0] * ref[1] - tvec[1] * ref[0])
        um = math.sqrt(sum(x * x for x in u))
        u = (u[0] / um, u[1] / um, u[2] / um)
        v = (tvec[1] * u[2] - tvec[2] * u[1],
             tvec[2] * u[0] - tvec[0] * u[2],
             tvec[0] * u[1] - tvec[1] * u[0])
        ring = []
        for j in range(8):
            a = 2 * math.pi * j / 8
            ring.append((cx + tube_r * (u[0] * math.cos(a) + v[0] * math.sin(a)),
                         cy + tube_r * (u[1] * math.cos(a) + v[1] * math.sin(a)),
                         z + tube_r * (u[2] * math.cos(a) + v[2] * math.sin(a))))
        rings.append(ring)
    for k in range(n):
        for j in range(8):
            jn = (j + 1) % 8
            p0, p1, p2, p3 = rings[k][j], rings[k][jn], rings[k + 1][jn], rings[k + 1][j]
            tris.append(facet(*cross_normal(p0, p1, p2), p0, p1, p2))
            tris.append(facet(*cross_normal(p0, p2, p3), p0, p2, p3))
    # cap both ends so the solid is watertight (trimesh caught an open tube)
    start, end = rings[0], rings[-1]
    centre0 = tuple(sum(p[i] for p in start) / len(start) for i in range(3))
    centre1 = tuple(sum(p[i] for p in end) / len(end) for i in range(3))
    for j in range(8):
        jn = (j + 1) % 8
        tris.append(facet(*cross_normal(centre0, start[jn], start[j]), centre0, start[jn], start[j]))
        tris.append(facet(*cross_normal(centre1, end[j], end[jn]), centre1, end[j], end[jn]))
    return tris


def main():
    os.makedirs(OUT, exist_ok=True)

    shell_mm3 = math.pi * (CF_OUTER_R**2 - (CF_OUTER_R - CF_WALL)**2) * CF_LEN
    shell_g = shell_mm3 / 1000 * CF_STEEL_DENSITY

    it_len = 2 * math.pi * IT_WIND_R * IT_TURNS
    it_mm3 = math.pi * ((IT_INNER_R + IT_WALL)**2 - IT_INNER_R**2) * it_len
    it_g = it_mm3 / 1000 * IT_AL_DENSITY

    res_shell_mm3 = 2 * math.pi * (RES_INNER_R + RES_WALL/2) * RES_WALL * RES_HEIGHT
    res_g = res_shell_mm3 / 1000 * RES_AL_DENSITY

    write_stl(os.path.join(OUT, "cold_finger.stl"),
              tube_triangles(CF_OUTER_R, CF_OUTER_R - CF_WALL, CF_LEN))
    write_stl(os.path.join(OUT, "inertance.stl"),
              helix_triangles(IT_INNER_R, IT_INNER_R + IT_WALL, IT_WIND_R, IT_PITCH, IT_TURNS))
    write_stl(os.path.join(OUT, "reservoir.stl"),
              tube_triangles(RES_INNER_R + RES_WALL, RES_INNER_R, RES_HEIGHT))

    total = shell_g + it_g + res_g
    report = [
        "Rime-01 5 g target — parametric parts mass report",
        "==================================================",
        f"Cold finger shell (steel OD9 L40 wall{CF_WALL}): {shell_g:.2f} g",
        f"Inertance tube (Al, wound {IT_TURNS} turns, {it_len:.0f} mm): {it_g:.2f} g",
        f"Reservoir (Al {RES_VOLUME_CM3} cm3 shell): {res_g:.2f} g",
        f"TOTAL: {total:.2f} g   (target 5 g; gap {total-5:.2f} g)",
        "",
        "Sources: cold finger TIPC/CAS 2011; inertance/reservoir baseline CERN 2023.",
        "Levers applied: Al reservoir, 2x frequency (half inertance), 10 cm3 reservoir.",
        "Remaining gap needs integration (shared walls, annular cavity) — not modelled.",
    ]
    with open(os.path.join(OUT, "mass_report.txt"), "w") as f:
        f.write("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
