from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R1, R2, R3, R4, C1, C2 = sp.symbols('R1 R2 R3 R4 C1 C2', positive=True)
    Vin, Vx, Vy, Vout = sp.symbols('Vin Vx Vy Vout')

    # Tow-Thomas biquad (2023-1 Final Q5), ideal op-amps
    # Op-amp 1: virtual ground at - terminal
    eq1 = sp.Eq((0 - Vin) / R1 + (0 - Vx) / R4 + (1 / R3 + s * C1) * (0 - Vout), 0)
    # Op-amp 2: virtual ground at - terminal
    eq2 = sp.Eq((0 - Vout) / R2 + s * C2 * (0 - Vy), 0)
    # Stage 3: inverting unity-gain stage (-1)
    eq3 = sp.Eq(Vx, -Vy)

    sol = sp.solve([eq1, eq2, eq3], [Vout, Vy, Vx])

    H_lp = sp.simplify(sol[Vy] / Vin)
    H_bp = sp.simplify(sol[Vout] / Vin)

    # Clear denominator form (matching R2*R3*R4*C1*C2*s^2 + R2*R4*C2*s + R3)
    num_lp, den_lp = sp.fraction(sp.together(H_lp))
    # Factor out R1 from denominator so denom depends only on R2, R3, R4, C1, C2
    num_tt = sp.simplify(num_lp / R1)
    den_tt = sp.collect(sp.expand(den_lp / R1), s)

    # Monic denominator form
    lead = sp.Poly(den_tt, s).LC()
    num_monic = sp.simplify(num_tt / lead)
    den_monic = sp.collect(sp.expand(den_tt / lead), s)

    wn_sq = sp.simplify(den_monic.coeff(s, 0))
    wn = sp.sqrt(wn_sq)
    wn_over_Q = sp.simplify(den_monic.coeff(s, 1))
    Q = sp.simplify(wn / wn_over_Q)
    dc_gain = sp.simplify(H_lp.subs(s, 0))

    # Numerical KCL verification
    subs_num = {
        R1: sp.Integer(1000), R2: sp.Integer(2000),
        R3: sp.Integer(5000), R4: sp.Integer(3000),
        C1: sp.Rational(1, 10**9), C2: sp.Rational(2, 10**9),
        Vin: sp.Integer(1), s: sp.Integer(10**5) * sp.I,
    }
    residuals = [
        sp.simplify((eq.lhs - eq.rhs).subs(sol).subs(subs_num))
        for eq in [eq1, eq2, eq3]
    ]

    lines = [
        "=== P5: Tow-Thomas Low-Pass Transfer Function (2023-1 Final Q5) ===",
        f"Vy/Vin (polynomial denom) = ({num_tt}) / ({den_tt})",
        f"Vy/Vin (cleared R1*...)   = ({sp.expand(num_lp)}) / ({sp.collect(sp.expand(den_lp), s)})",
        f"Vy/Vin (monic denom)      = ({num_monic}) / ({den_monic})",
        f"Check BP Vout/Vin         = ({sp.simplify(sp.fraction(sp.together(H_bp))[0] / R1)}) / ({den_tt})",
        f"DC gain H_lp(0)           = {dc_gain}",
        f"wn^2                      = {wn_sq}",
        f"wn                        = {wn}",
        f"wn/Q                      = {wn_over_Q}",
        f"Q                         = {Q}",
        f"Limit s->0                = {sp.limit(H_lp, s, 0)}",
        f"Limit s->oo               = {sp.limit(H_lp, s, sp.oo)}",
        f"KCL numerical residuals   = {residuals}",
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p5-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
