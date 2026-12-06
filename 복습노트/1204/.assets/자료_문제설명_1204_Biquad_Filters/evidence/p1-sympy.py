from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R1, R2, R3, R4, C1, C2 = sp.symbols('R1 R2 R3 R4 C1 C2', positive=True)
    Vin, Vx, Vy, Vm, Vout = sp.symbols('Vin Vx Vy Vm Vout')

    # Ideal op-amp: V+ = Vx, V- = Vm, V+ = V-, zero input currents
    eq_opamp = sp.Eq(Vm, Vx)
    eq_kcl_vm = sp.Eq(Vm / R4 + (Vm - Vout) / R3, 0)
    eq_kcl_vx = sp.Eq((Vx - Vy) / R2 + s * C2 * Vx, 0)
    eq_kcl_vy = sp.Eq((Vy - Vin) / R1 + (Vy - Vx) / R2 + s * C1 * (Vy - Vout), 0)

    sol = sp.solve([eq_opamp, eq_kcl_vm, eq_kcl_vx, eq_kcl_vy], [Vx, Vy, Vm, Vout])
    H = sp.simplify(sol[Vout] / Vin)

    # Express in standard forms
    num, den = sp.fraction(sp.together(H))
    # Divide num and den by R4 so constant term in denominator is 1
    num_norm1 = sp.simplify(num / R4)
    den_norm1 = sp.collect(sp.expand(den / R4), s)

    # Express in monic denominator form: s^2 + (wn/Q)*s + wn^2
    lead = sp.Poly(den_norm1, s).LC()
    num_monic = sp.simplify(num_norm1 / lead)
    den_monic = sp.collect(sp.expand(den_norm1 / lead), s)

    # Using K = 1 + R3/R4
    K = sp.Symbol('K', positive=True)
    H_K = sp.simplify(H.subs(R3, (K - 1) * R4))
    num_K, den_K = sp.fraction(sp.together(H_K))
    den_K = sp.collect(sp.expand(den_K), s)

    # Extract wn, Q, DC gain
    wn_sq = sp.simplify(den_monic.coeff(s, 0))
    wn = sp.sqrt(wn_sq)
    wn_over_Q = sp.simplify(den_monic.coeff(s, 1))
    Q = sp.simplify(wn / wn_over_Q)
    dc_gain = sp.simplify(H.subs(s, 0))

    # Limit and special-case checks
    H_unity_gain = sp.simplify(H.subs(R3, 0))
    lim_s0 = sp.limit(H, s, 0)
    lim_sinf = sp.limit(H, s, sp.oo)

    # Numerical KCL residual check
    subs_num = {R1: sp.Rational(10000), R2: sp.Rational(10000),
                R3: sp.Rational(10000), R4: sp.Rational(10000),
                C1: sp.Rational(1, 10**8), C2: sp.Rational(1, 10**8),
                Vin: sp.Integer(1), s: sp.Integer(10000) * sp.I}
    residuals = [
        sp.simplify((eq.lhs - eq.rhs).subs(sol).subs(subs_num))
        for eq in [eq_opamp, eq_kcl_vm, eq_kcl_vx, eq_kcl_vy]
    ]

    lines = [
        "=== P1: Sallen-Key Low-Pass Filter with Passband Gain K (2021-1 Final Q6) ===",
        f"Vout/Vin (with constant term 1 in denom) = ({num_norm1}) / ({den_norm1})",
        f"Vout/Vin (cleared R4 in denom)         = ({sp.expand(num)}) / ({sp.collect(sp.expand(den), s)})",
        f"Vout/Vin (monic denom)                 = ({num_monic}) / ({den_monic})",
        f"Vout/Vin (in terms of K = 1 + R3/R4)   = ({num_K}) / ({den_K})",
        f"DC gain H(0)                           = {dc_gain}",
        f"wn^2                                   = {wn_sq}",
        f"wn                                     = {wn}",
        f"wn/Q                                   = {wn_over_Q}",
        f"Q                                      = {Q}",
        f"Special case R3=0 (K=1)                = {H_unity_gain}",
        f"Limit s->0                             = {lim_s0}",
        f"Limit s->oo                            = {lim_sinf}",
        f"KCL/op-amp numerical residuals         = {residuals}",
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p1-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
