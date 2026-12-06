from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R1, R2, R3, R4, C1, C2 = sp.symbols('R1 R2 R3 R4 C1 C2', positive=True)
    Vin, Vx, Vy, Vout = sp.symbols('Vin Vx Vy Vout')

    # Derive Tow-Thomas from Fig. 15.37
    eq1 = sp.Eq((0 - Vin) / R1 + (0 - Vx) / R4 + (1 / R3 + s * C1) * (0 - Vout), 0)
    eq2 = sp.Eq((0 - Vout) / R2 + s * C2 * (0 - Vy), 0)
    eq3 = sp.Eq(Vx, -Vy)
    sol = sp.solve([eq1, eq2, eq3], [Vout, Vy, Vx])

    H_bp = sp.simplify(sol[Vout] / Vin)
    H_lp = sp.simplify(sol[Vy] / Vin)

    # Confirm denominator matches Eq. (15.114): R2*R3*R4*C1*C2*s^2 + R2*R4*C2*s + R3
    den_15_114 = R2 * R3 * R4 * C1 * C2 * s**2 + R2 * R4 * C2 * s + R3
    den_derived = sp.collect(sp.expand(sp.fraction(sp.together(H_lp))[1] / R1), s)
    assert sp.simplify(den_derived - den_15_114) == 0

    den_monic = sp.collect(sp.expand(den_15_114 / (R2 * R3 * R4 * C1 * C2)), s)
    wn = sp.sqrt(sp.simplify(den_monic.coeff(s, 0)))
    bw = sp.simplify(den_monic.coeff(s, 1))  # wn / Q
    Q = sp.simplify(wn / bw)

    H_bp_peak = sp.simplify(H_bp.subs(s, sp.I * wn))
    H_lp_dc = sp.simplify(H_lp.subs(s, 0))

    # Partial derivatives proving orthogonal / sequential independence
    dwn_dR3 = sp.diff(wn, R3)
    dQ_dR3 = sp.simplify(sp.diff(Q, R3))
    dbw_dR3 = sp.simplify(sp.diff(bw, R3))

    dwn_dR1 = sp.diff(wn, R1)
    dQ_dR1 = sp.diff(Q, R1)
    dGbp_dR1 = sp.simplify(sp.diff(H_bp_peak, R1))
    dGlp_dR1 = sp.simplify(sp.diff(H_lp_dc, R1))

    # Equal-C scaling check: if C1 = C2 = C, Q does not depend on C
    C = sp.Symbol('C', positive=True)
    wn_eqC = sp.simplify(wn.subs({C1: C, C2: C}))
    Q_eqC = sp.simplify(Q.subs({C1: C, C2: C}))
    dQ_dC = sp.diff(Q_eqC, C)

    # Jacobian of (wn, Q, H_lp_dc) wrt (R2, R3, R1) is upper/lower triangular
    J = sp.Matrix([
        [sp.diff(wn, R2), sp.diff(wn, R3), sp.diff(wn, R1)],
        [sp.diff(Q, R2), sp.diff(Q, R3), sp.diff(Q, R1)],
        [sp.diff(H_lp_dc, R2), sp.diff(H_lp_dc, R3), sp.diff(H_lp_dc, R1)],
    ])
    det_J = sp.simplify(J.det())

    # Concrete numerical demonstration of independent Q tuning via R3
    base = {R1: 1000, R2: 1000, R4: 1000, C1: 1e-9, C2: 1e-9}
    demo_lines = []
    for r3_val in [1000, 5000, 10000]:
        wn_val = float(wn.subs(base).subs(R3, r3_val))
        Q_val = float(Q.subs(base).subs(R3, r3_val))
        glp_val = float(H_lp_dc.subs(base).subs(R3, r3_val))
        gbp_val = float(H_bp_peak.subs(base).subs(R3, r3_val))
        demo_lines.append(
            f"  R3={r3_val:>5} Ohm -> wn={wn_val:.3e} rad/s (constant!), Q={Q_val:.2f}, H_lp(0)={glp_val:.2f}, H_bp(j*wn)={gbp_val:.2f}"
        )

    lines = [
        "=== P6: Tow-Thomas Biquad Independent Tuning of wn and Q (E15.20) ===",
        f"Denominator check (derived - Eq.15.114) = {sp.simplify(den_derived - den_15_114)}",
        f"wn       = {wn}",
        f"wn / Q   = {bw}",
        f"Q        = {Q}",
        f"H_bp(j*wn) = {H_bp_peak},   H_lp(0) = {H_lp_dc}",
        "--- Independence Proof ---",
        f"d(wn)/dR3 = {dwn_dR3}  (wn is strictly independent of R3)",
        f"d(Q)/dR3  = {dQ_dR3}   (Q scales linearly with R3)",
        f"d(wn/Q)/dR3 = {dbw_dR3} (bandwidth depends only on R3, C1)",
        f"d(wn)/dR1 = {dwn_dR1}, d(Q)/dR1 = {dQ_dR1} (gain resistor R1 affects neither wn nor Q)",
        f"If C1=C2=C: wn={wn_eqC}, Q={Q_eqC}, dQ/dC={dQ_dC}",
        f"Triangular Jacobian det d(wn, Q, H_lp(0))/d(R2, R3, R1) = {det_J} (nonzero everywhere)",
        "Sequential independent tuning protocol:",
        "  1) Set wn via R2, R4, C1, C2 (without using R3 or R1).",
        "  2) Set Q independently via R3 (leaves wn unchanged because d(wn)/dR3 = 0).",
        "  3) Set gain independently via R1 (leaves both wn and Q unchanged).",
        "Numerical demonstration (R1=R2=R4=1k, C1=C2=1nF):",
        *demo_lines,
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p6-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
