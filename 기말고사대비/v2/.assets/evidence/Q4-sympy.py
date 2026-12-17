#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q4 (KHN Biquad BPF H(s) + R5, R6 design).

Matches solution-style.md `calc-01-unit-node-kcl`:
3-coefficient substitution (a, b, c) + V_Y = 1 reverse substitution + c -> b design cascade.
"""
import sympy as sp


def main() -> None:
    s = sp.Symbol("s")
    R1, R2, R3, R4, R5, R6, C1, C2, Vin = sp.symbols(
        "R_1 R_2 R_3 R_4 R_5 R_6 C_1 C_2 V_in", positive=True
    )
    Vout, VX, VY = sp.symbols("V_out V_X V_Y")

    # Ideal op-amp equations:
    # Summing stage: V+ = (R5*Vin + R4*VX)/(R4+R5), V- = (R6*VY + R3*Vout)/(R3+R6), V+ = V-
    Vplus = (R5 * Vin + R4 * VX) / (R4 + R5)
    eq_sum = sp.Eq(Vout, (1 + R6 / R3) * Vplus - (R6 / R3) * VY)
    eq_int1 = sp.Eq(VX, -Vout / (s * R1 * C1))
    eq_int2 = sp.Eq(VY, -VX / (s * R2 * C2))

    sol = sp.solve([eq_sum, eq_int1, eq_int2], [Vout, VX, VY])
    H_HP = sp.simplify(sol[Vout] / Vin)
    H_BP = sp.simplify(sol[VX] / Vin)
    H_LP = sp.simplify(sol[VY] / Vin)

    # 3-coefficient substitution: V_out = a*V_in + b*V_X - c*V_Y
    a = (1 + R6 / R3) * R5 / (R4 + R5)
    b = (1 + R6 / R3) * R4 / (R4 + R5)
    c = R6 / R3
    assert sp.simplify(eq_sum.rhs - (a * Vin + b * VX - c * VY)) == 0
    assert sp.simplify(b - (1 + c) / (1 + R5 / R4)) == 0
    assert sp.simplify(a / b - R5 / R4) == 0

    # V_Y = 1 reverse substitution: V_X = -s*R2*C2, V_out = s^2*R1*R2*C1*C2
    VY_u = sp.Integer(1)
    VX_u = -s * R2 * C2 * VY_u
    Vout_u = -s * R1 * C1 * VX_u
    aVin_u = sp.expand(Vout_u - b * VX_u + c * VY_u)
    assert sp.simplify(aVin_u - (s**2 * R1 * R2 * C1 * C2 + b * s * R2 * C2 + c)) == 0

    H_BP_unit = sp.simplify((a * VX_u) / aVin_u)
    assert sp.simplify(H_BP - H_BP_unit) == 0

    # Standard 2nd-order form after dividing by R1*R2*C1*C2
    wn2 = c / (R1 * R2 * C1 * C2)
    wn_over_Q = b / (R1 * C1)
    denom = s**2 + wn_over_Q * s + wn2
    assert sp.simplify(H_BP - (-(a / (R1 * C1)) * s) / denom) == 0

    # Limit checks: s = 0 and s -> oo
    assert sp.limit(H_BP, s, 0) == 0
    assert sp.limit(H_BP, s, sp.oo) == 0

    # Reference check for HPF/LPF relation noted in explanation
    assert sp.simplify(H_HP - (-s * R1 * C1) * H_BP) == 0
    assert sp.simplify(H_LP - (-1 / (s * R2 * C2)) * H_BP) == 0

    wn = sp.sqrt(wn2)
    Q_expr = sp.simplify(wn / wn_over_Q)
    assert sp.simplify(Q_expr - (1 / b) * sp.sqrt(c * (R1 * C1) / (R2 * C2))) == 0

    # BPF peak gain at s = j*wn:
    H_BP_peak = sp.simplify(H_BP.subs(s, sp.I * wn))
    assert sp.simplify(H_BP_peak + a / b) == 0
    assert sp.simplify(H_BP_peak + R5 / R4) == 0

    # --- Part (2) Design: fixed C1=C2=10 pF, R1=R2=10 kOhm, R3=2 kOhm, R4=5 kOhm ---
    # Target: wn = 20 Mrad/s, Q = 2
    C_val = sp.Rational(10, 10**12)
    R1_val = sp.Integer(10000)
    R2_val = sp.Integer(10000)
    R3_val = sp.Integer(2000)
    R4_val = sp.Integer(5000)
    wn_target = sp.Integer(20_000_000)
    Q_target = sp.Integer(2)

    fixed = {C1: C_val, C2: C_val, R1: R1_val, R2: R2_val, R3: R3_val, R4: R4_val}

    # Cascade 1: wn^2 -> c -> R6
    c_val = sp.simplify(wn_target**2 * (R1_val * C_val) ** 2)
    assert c_val == sp.Integer(4)
    R6_sol = sp.solve(sp.Eq(c.subs(fixed), c_val), R6)[0]
    assert R6_sol == sp.Integer(8000)

    # Cascade 2: wn/Q -> b -> R5 via b = (1 + c)/(1 + R5/R4)
    b_val = sp.simplify((wn_target / Q_target) * (R1_val * C_val))
    assert b_val == sp.Integer(1)
    R5_sol = sp.solve(sp.Eq((1 + c_val) / (1 + R5 / R4_val), b_val), R5)[0]
    assert R5_sol == sp.Integer(20000)

    subs_all = {**fixed, R5: R5_sol, R6: R6_sol}
    wn_chk = sp.simplify(wn.subs(subs_all))
    Q_chk = sp.simplify(Q_expr.subs(subs_all))
    peak_gain_chk = sp.Abs(sp.simplify(H_BP.subs(subs_all).subs(s, sp.I * wn_chk)))

    assert wn_chk == wn_target
    assert Q_chk == Q_target
    assert peak_gain_chk == sp.Integer(4)

    lines = [
        "=== Q4: KHN Biquad BPF H(s) & R5, R6 Design (3-coeff a,b,c + V_Y=1) ===",
        "V_out = a*V_in + b*V_X - c*V_Y, where a=(1+R6/R3)*R5/(R4+R5), b=(1+R6/R3)*R4/(R4+R5), c=R6/R3",
        "V_Y = 1 => V_X = -s*R2*C2, V_out = s^2*R1*R2*C1*C2 => a*V_in = s^2*R1*R2*C1*C2 + b*s*R2*C2 + c",
        "H_BP(s) = a*V_X/(a*V_in) = -[a/(R1*C1)]*s / [s^2 + (b/(R1*C1))*s + c/(R1*R2*C1*C2)]",
        "w_n = sqrt(c/(R1*R2*C1*C2)), Q = (1/b)*sqrt(c*(R1*C1)/(R2*C2)), |H_BP(j*w_n)| = a/b = R5/R4",
        "Fixed: C1=C2=10 pF, R1=R2=10 kOhm, R3=2 kOhm, R4=5 kOhm (R1*C1 = R2*C2 = 100 ns)",
        f"Cascade (wn=20 Mrad/s, Q=2): c = {int(c_val)} => R6 = {int(R6_sol)/1e3:.1f} kOhm; b = {int(b_val)} => R5 = {int(R5_sol)/1e3:.1f} kOhm",
        f"Back-check: wn = {int(wn_chk)/1e6:.1f} Mrad/s, Q = {int(Q_chk)}, |H_BP(j*wn)| = {int(peak_gain_chk)} V/V",
        "ALL Q4 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
