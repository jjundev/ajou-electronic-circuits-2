from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R1, R2, R3, R4, R5, R6, C1, C2 = sp.symbols(
        'R1 R2 R3 R4 R5 R6 C1 C2', positive=True
    )
    Vin, Vx, Vy, Vout, Vp, Vm = sp.symbols('Vin Vx Vy Vout Vp Vm')

    # Part (1a): First op-amp summer stage (Vout in terms of Vin, Vx, Vy)
    eq_vp = sp.Eq((Vp - Vin) / R4 + (Vp - Vx) / R5, 0)
    eq_vm = sp.Eq((Vm - Vy) / R3 + (Vm - Vout) / R6, 0)
    eq_vshort = sp.Eq(Vp, Vm)

    sol_summer = sp.solve([eq_vp, eq_vm, eq_vshort], [Vp, Vm, Vout])
    Vout_summer = sp.simplify(sol_summer[Vout])
    # Collect by Vin, Vx, Vy
    Vout_by_inputs = (
        sp.factor(sp.diff(Vout_summer, Vin)) * Vin
        + sp.factor(sp.diff(Vout_summer, Vx)) * Vx
        + sp.factor(sp.diff(Vout_summer, Vy)) * Vy
    )
    assert sp.simplify(Vout_summer - Vout_by_inputs) == 0

    # Part (1b): Full KHN biquad with two inverting integrators
    eq_int1 = sp.Eq((0 - Vout) / R1 + s * C1 * (0 - Vx), 0)
    eq_int2 = sp.Eq((0 - Vx) / R2 + s * C2 * (0 - Vy), 0)

    sol_full = sp.solve([eq_vp, eq_vm, eq_vshort, eq_int1, eq_int2], [Vp, Vm, Vout, Vx, Vy])

    H_bp = sp.simplify(sol_full[Vx] / Vin)
    H_hp = sp.simplify(sol_full[Vout] / Vin)
    H_lp = sp.simplify(sol_full[Vy] / Vin)

    # Put H_bp in monic denominator form and cleared polynomial form
    num_bp, den_bp = sp.fraction(sp.together(H_bp))
    den_bp_poly = sp.Poly(sp.expand(den_bp), s)
    lead_bp = den_bp_poly.LC()
    num_bp_monic = sp.factor(num_bp / lead_bp)
    den_bp_monic = (
        s**2
        + sp.factor(den_bp_poly.coeff_monomial(s) / lead_bp) * s
        + sp.factor(den_bp_poly.coeff_monomial(1) / lead_bp)
    )
    num_bp_factored = sp.factor(num_bp)
    den_bp_factored = (
        sp.factor(den_bp_poly.coeff_monomial(s**2)) * s**2
        + sp.factor(den_bp_poly.coeff_monomial(s)) * s
        + sp.factor(den_bp_poly.coeff_monomial(1))
    )

    wn_sq = sp.simplify(den_bp_monic.coeff(s, 0))
    wn = sp.sqrt(wn_sq)
    wn_over_Q = sp.simplify(den_bp_monic.coeff(s, 1))
    Q = sp.simplify(wn / wn_over_Q)
    peak_gain_bp = sp.simplify(H_bp.subs(s, sp.I * wn))

    # Part (2): Numerical design for R5 and R6
    given = {
        C1: sp.Rational(10, 10**12),   # 10 pF
        C2: sp.Rational(10, 10**12),   # 10 pF
        R1: sp.Integer(1000),          # 1 kOhm
        R2: sp.Integer(1000),          # 1 kOhm
        R3: sp.Integer(1000),          # 1 kOhm
        R4: sp.Integer(1000),          # 1 kOhm
    }
    target_wn = sp.Integer(200_000_000)  # 200 M rad/s
    target_Q = sp.Integer(4)

    eq_wn = sp.Eq(wn_sq.subs(given), target_wn**2)
    eq_Q = sp.Eq(Q.subs(given), target_Q)
    sol_design = sp.solve([eq_wn, eq_Q], [R5, R6], dict=True)
    assert len(sol_design) == 1
    R5_val = sol_design[0][R5]
    R6_val = sol_design[0][R6]

    # Verify design values directly in H_bp
    H_bp_num = sp.simplify(H_bp.subs(given).subs({R5: R5_val, R6: R6_val}))
    wn_check = sp.simplify(wn.subs(given).subs({R5: R5_val, R6: R6_val}))
    Q_check = sp.simplify(Q.subs(given).subs({R5: R5_val, R6: R6_val}))
    gain_check = sp.simplify(peak_gain_bp.subs(given).subs({R5: R5_val, R6: R6_val}))

    lines = [
        "=== P3: KHN Biquad Band-Pass Filter Derivation & Design (2021-1 Final Q5) ===",
        "--- Part (1) ---",
        f"Vout(Vin, Vx, Vy) = {Vout_by_inputs}",
        f"  Coeff of Vin    = {sp.factor(sp.diff(Vout_summer, Vin))}",
        f"  Coeff of Vx     = {sp.factor(sp.diff(Vout_summer, Vx))}",
        f"  Coeff of Vy     = {sp.factor(sp.diff(Vout_summer, Vy))}",
        f"Band-pass Vx/Vin (factored) = ({num_bp_factored}) / ({den_bp_factored})",
        f"Band-pass Vx/Vin (monic)    = ({num_bp_monic}) / ({den_bp_monic})",
        f"Check HP Vout/Vin        = {sp.factor(H_hp)}",
        f"Check LP Vy/Vin          = {sp.factor(H_lp)}",
        f"wn^2                     = {wn_sq}",
        f"wn                       = {wn}",
        f"wn/Q                     = {wn_over_Q}",
        f"Q                        = {Q}",
        f"BP peak gain at j*wn     = {peak_gain_bp}",
        "--- Part (2) ---",
        f"R6 (exact) = {R6_val} Ohm = {float(R6_val)/1e3:.6g} kOhm",
        f"R5 (exact) = {R5_val} Ohm = {float(R5_val)/1e3:.6g} kOhm",
        f"Verify wn  = {wn_check} rad/s ({float(wn_check)/1e6:.6g} M rad/s)",
        f"Verify Q   = {Q_check}",
        f"Verify BP gain at j*wn = {gain_check}",
        f"Numerical H_bp(s) = {H_bp_num}",
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p3-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
