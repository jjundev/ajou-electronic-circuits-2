import sympy as sp


def main() -> None:
    s, Vin, Vx, Vp, Vout = sp.symbols("s Vin Vx Vp Vout")
    R1, R2, C1, C2, A = sp.symbols("R1 R2 C1 C2 A", positive=True)

    # 1) Ideal op-amp nodal analysis (Vp = Vout, zero input current into + terminal)
    kcl_vp_ideal = sp.Eq((Vout - Vx) * s * C2 + Vout / R1, 0)
    kcl_vx_ideal = sp.Eq(
        (Vx - Vin) * s * C1 + (Vx - Vout) / R2 + (Vx - Vout) * s * C2, 0
    )
    sol_ideal = sp.solve([kcl_vp_ideal, kcl_vx_ideal], [Vx, Vout])
    H_ideal = sp.factor(sp.simplify(sol_ideal[Vout] / Vin))
    print(f"(1) Ideal H(s) = Vout/Vin = {H_ideal}")

    # Cross-check via finite op-amp gain A -> infinity
    kcl_vp_fin = sp.Eq((Vp - Vx) * s * C2 + Vp / R1, 0)
    kcl_vx_fin = sp.Eq((Vx - Vin) * s * C1 + (Vx - Vout) / R2 + (Vx - Vp) * s * C2, 0)
    opamp_eq = sp.Eq(Vout, A * (Vp - Vout))
    sol_fin = sp.solve([kcl_vp_fin, kcl_vx_fin, opamp_eq], [Vx, Vp, Vout])
    H_fin = sp.simplify(sol_fin[Vout] / Vin)
    H_limit = sp.factor(sp.limit(H_fin, A, sp.oo))
    assert sp.simplify(H_ideal - H_limit) == 0, "Ideal and finite-gain limit mismatch!"
    print(f"    Finite-gain limit (A -> oo) matches exactly: {H_limit}")

    # Monic biquad denominator form: H(s) = s^2 / (s^2 + (w_n/Q)*s + w_n^2)
    num, den = sp.fraction(H_ideal)
    den_poly = sp.Poly(sp.expand(den), s)
    lead = den_poly.LC()
    den_monic = sp.Poly(sp.expand(den / lead), s)
    num_monic = sp.simplify(num / lead)
    print(f"    Monic form: ({num_monic}) / ({den_monic.as_expr()})")

    c1_coeff = sp.simplify(den_monic.coeff_monomial(s))
    c0_coeff = sp.simplify(den_monic.coeff_monomial(1))
    wn_expr = sp.simplify(sp.sqrt(c0_coeff))
    Q_expr = sp.simplify(wn_expr / c1_coeff)
    print(f"    omega_n = {wn_expr}")
    print(f"    Q       = {Q_expr}")

    # Sanity checks: DC, high-freq, equal-C simplification
    assert sp.limit(H_ideal, s, 0) == 0
    assert sp.limit(H_ideal, s, sp.oo) == 1
    C = sp.symbols("C", positive=True)
    Q_equal_C = sp.simplify(Q_expr.subs({C1: C, C2: C}))
    print(f"    When C1=C2=C, Q = {Q_equal_C}")

    # 2) Numerical design calculation (exact rational arithmetic in SymPy)
    # C1 = C2 = 1 pF, R2 = 10 kOhm, omega_n = 50 Mrad/s
    subs_2 = {
        C1: sp.Rational(1, 10**12),
        C2: sp.Rational(1, 10**12),
        R2: sp.Integer(10000),
    }
    wn_target = sp.Integer(50 * 10**6)
    wn_sq_eq = sp.Eq(wn_expr.subs(subs_2) ** 2, wn_target**2)
    R1_val = sp.solve(wn_sq_eq, R1)[0]
    Q_val = sp.simplify(Q_expr.subs({**subs_2, R1: R1_val}))

    print(f"\n(2) Given: C1 = C2 = 1 pF, R2 = 10 kOhm, omega_n = 50e6 rad/s")
    print(f"    R1 = {R1_val} Ohm = {sp.N(R1_val / 1000)} kOhm")
    print(f"    Q  = {Q_val}")

    # Verify by substituting back into H(s)
    H_num = sp.simplify(H_ideal.subs({**subs_2, R1: R1_val}))
    print(f"    Substituted H(s) = {sp.factor(H_num)}")
    H_at_wn = sp.simplify(H_num.subs(s, sp.I * wn_target))
    print(f"    H(j*omega_n) = {H_at_wn}, |H(j*omega_n)| = {sp.Abs(H_at_wn)}")
    assert sp.Abs(H_at_wn) == Q_val
    assert R1_val == 40000
    assert Q_val == 1


if __name__ == "__main__":
    main()
