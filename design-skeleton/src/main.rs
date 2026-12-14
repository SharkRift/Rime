//! Rime design skeleton -- Zero-1 pulse-tube cryocooler sizing.
//!
//! Zero dependencies on purpose: every line can be read and checked.
//! Rule of this project: state which numbers are MEASURED (external baseline),
//! which are DERIVED (exact arithmetic), and which are ROUGH (order of magnitude,
//! must be confirmed by experiment or REGEN simulation).
//!
//! Sources for constants are written next to each value. Do not change a constant
//! without updating its source comment.

use std::f64::consts::PI;

// ---------------------------------------------------------------------------
// Physical constants (not design choices)
// ---------------------------------------------------------------------------
const T_HOT_K: f64 = 300.0;       // room temperature, K
const T_COLD_K: f64 = 77.0;       // REBCO operating point, K (fixed, see README)
const HE_R: f64 = 2077.0;         // helium specific gas constant, J/(kg*K)
const HE_CP: f64 = 5193.0;        // helium cp at ~300 K, J/(kg*K)

// ---------------------------------------------------------------------------
// MEASURED baseline -- miniature pulse tube, TIPC/CAS 2021 (CERN 2023 talk table)
// 1.6 W @ 77 K, total 598 g, relative Carnot 7.16%, 120 Hz, 4.0 MPa charge,
// twin-opposed piston D=9 mm, stroke +/-4 mm, regenerator ID 5.5 / L 46 mm.
// This is a real published machine. We scale FROM it; we do not invent from zero.
// ---------------------------------------------------------------------------
const BASE_Q_COLD_W: f64 = 1.6;
const BASE_REL_CARNOT: f64 = 0.0716;
const BASE_MASS_G: f64 = 598.0;

/// A complete, editable design point. Change these to explore the design space.
#[derive(Clone, Copy, Debug)]
struct Design {
    q_cold_w: f64,            // required cooling at 77 K, W
    rel_carnot: f64,          // fraction of Carnot COP the machine actually reaches
    freq_hz: f64,             // operating frequency, Hz
    charge_pressure_pa: f64,  // mean helium pressure, Pa
    piston_d_mm: f64,         // compressor piston diameter, mm
    stroke_mm: f64,           // peak-to-peak piston travel, mm
}

impl Default for Design {
    fn default() -> Self {
        Self {
            q_cold_w: 0.100,          // Zero-1 acceptance: >=100 mW
            rel_carnot: BASE_REL_CARNOT,
            freq_hz: 120.0,
            charge_pressure_pa: 4.0e6,
            piston_d_mm: 9.0,
            stroke_mm: 8.0,           // +/-4 mm
        }
    }
}

// ---------------------------------------------------------------------------
// DERIVED quantities -- exact arithmetic, no hidden models
// ---------------------------------------------------------------------------

/// Carnot COP between two reservoirs. Exact.
fn carnot_cop(t_cold: f64, t_hot: f64) -> f64 {
    t_cold / (t_hot - t_cold)
}

/// Real COP = Carnot COP times the achieved fraction. Exact by definition.
fn actual_cop(carnot: f64, rel_carnot: f64) -> f64 {
    carnot * rel_carnot
}

/// Electrical input needed to deliver q_cold at a given COP. Exact.
fn input_power(q_cold_w: f64, cop: f64) -> f64 {
    q_cold_w / cop
}

/// Compressor swept volume per cycle, mm^3. Exact cylinder geometry.
fn swept_volume_mm3(d_mm: f64, stroke_mm: f64) -> f64 {
    PI / 4.0 * d_mm * d_mm * stroke_mm
}

/// Ideal-gas helium density at charge pressure and room temperature, kg/m^3.
fn helium_density(p_pa: f64, t_k: f64) -> f64 {
    p_pa / (HE_R * t_k)
}

/// Mass of helium shuttled per second by the piston, kg/s.
/// NOTE: this is the OSCILLATING mass flow amplitude, not a net through-flow.
/// A pulse tube has zero net mass flow -- it sloshes back and forth.
fn oscillating_mass_flow(v_mm3: f64, freq_hz: f64, rho: f64) -> f64 {
    v_mm3 * 1.0e-9 * freq_hz * rho
}

/// Upper-bound enthalpy flux if every shuttled gram crossed the full delta-T.
/// ROUGH: assumes perfect phase and perfect regenerator. Reality is far below;
/// the gap is exactly what regenerator effectiveness + phase tuning must recover.
fn enthalpy_flux_upper(mdot: f64, delta_t: f64) -> f64 {
    mdot * HE_CP * delta_t
}

fn print_report(d: Design) {
    let cop_c = carnot_cop(T_COLD_K, T_HOT_K);
    let cop_a = actual_cop(cop_c, d.rel_carnot);
    let p_in = input_power(d.q_cold_w, cop_a);
    let v_sw = swept_volume_mm3(d.piston_d_mm, d.stroke_mm);
    let rho = helium_density(d.charge_pressure_pa, T_HOT_K);
    let mdot = oscillating_mass_flow(v_sw, d.freq_hz, rho);
    let flux_up = enthalpy_flux_upper(mdot, 20.0); // 20 K shuttled gas swing, rough

    println!("RIME DESIGN SKELETON -- Zero-1");
    println!("==============================================================");
    println!("INPUT (editable design point)");
    println!("  cooling at 77 K      : {:.3} W", d.q_cold_w);
    println!("  relative Carnot      : {:.2} %", d.rel_carnot * 100.0);
    println!("  frequency            : {:.0} Hz", d.freq_hz);
    println!("  charge pressure      : {:.1} MPa", d.charge_pressure_pa / 1.0e6);
    println!("  piston D x stroke    : {:.1} mm x {:.1} mm", d.piston_d_mm, d.stroke_mm);

    println!();
    println!("DERIVED -- exact arithmetic");
    println!("  Carnot COP           : {:.4}", cop_c);
    println!("  actual COP           : {:.4}", cop_a);
    println!("  electrical input     : {:.2} W", p_in);
    println!("  swept volume / cycle : {:.1} mm^3", v_sw);
    println!("  He density @ {:.0} K    : {:.3} kg/m^3", T_HOT_K, rho);
    println!("  oscillating mass flow: {:.3e} kg/s", mdot);

    println!();
    println!("BASELINE COMPARISON (published 598 g machine, 1.6 W @ 77 K)");
    let base_cop = actual_cop(cop_c, BASE_REL_CARNOT);
    let base_pin = input_power(BASE_Q_COLD_W, base_cop);
    let scale = BASE_Q_COLD_W / d.q_cold_w;
    println!("  baseline input       : {:.1} W", base_pin);
    println!("  baseline mass        : {:.0} g", BASE_MASS_G);
    println!("  linear mass estimate : {:.1} g  (baseline / {:.0}; ASSUMES same efficiency)",
             BASE_MASS_G / scale, scale);
    println!("  WARNING: small machines usually have LOWER relative Carnot,");
    println!("           so real mass will exceed this linear estimate.");

    println!();
    println!("ROUGH -- order of magnitude only, must be verified");
    println!("  enthalpy flux upper  : {:.1} W", flux_up);
    println!("  gap to real cooling  : {:.0}x", flux_up / d.q_cold_w);
    println!("  That gap is NOT wasted -- it is the work of regenerator");
    println!("  effectiveness and phase tuning. Closing it IS the project.");

    println!();
    println!("BUDGET TABLE -- input power for 100 mW at different real efficiencies");
    println!("  rel Carnot | actual COP | input for 100 mW");
    for rel in [0.03, 0.05, 0.0716, 0.10, 0.15] {
        let cop = actual_cop(cop_c, rel);
        let pin = input_power(0.1, cop);
        println!("     {:5.2} %  |   {:.4}    |   {:5.2} W", rel * 100.0, cop, pin);
    }

    println!();
    println!("WHAT THIS MODEL DOES NOT DO (do not treat outputs as design truth)");
    println!("  - no regenerator effectiveness model (needs REGEN or experiment)");
    println!("  - no inertance tube phase calculation (need impedance model)");
    println!("  - no conduction / radiation heat leak budget");
    println!("  - no compressor efficiency or dead volume");
    println!("  These are the next modules to add, one at a time, each verified.");
}

fn main() {
    print_report(Design::default());
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn carnov_at_77_300() {
        let c = carnot_cop(77.0, 300.0);
        assert!((c - 0.345291479821).abs() < 1e-9);
    }

    // Expected values recomputed with calc at full precision (77/223, no truncation).
    // An earlier draft truncated Carnot COP to 0.345202; the tests caught it.
    #[test]
    fn actual_cop_matches_paper() {
        let c = actual_cop(carnot_cop(77.0, 300.0), 0.0716);
        assert!((c - 0.0247228699552).abs() < 1e-12);
    }

    #[test]
    fn baseline_input_power() {
        let p = input_power(1.6, actual_cop(carnot_cop(77.0, 300.0), 0.0716));
        assert!((p - 64.7174054995).abs() < 1e-8);
    }

    #[test]
    fn target_input_power() {
        let p = input_power(0.1, actual_cop(carnot_cop(77.0, 300.0), 0.0716));
        assert!((p - 4.04483784372).abs() < 1e-8);
    }

    #[test]
    fn swept_volume_matches_calc() {
        let v = swept_volume_mm3(9.0, 8.0);
        assert!((v - 508.938009624).abs() < 1e-6);
    }

    #[test]
    fn helium_density_matches_calc() {
        let rho = helium_density(4.0e6, 300.0);
        assert!((rho - 6.41951532659).abs() < 1e-8);
    }
}
