#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q4 (KHN Biquad BPF H(s) + R5, R6 design)."""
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

    # Coefficient substitution a = 1 + R6/R3, b = R4/(R4+R5)
    a = 1 + R6 / R3
    b = R4 / (R4 + R5)
    wn2 = (R6 / R3) / (R1 * R2 * C1 * C2)
    wn_over_Q = a * b / (R1 * C1)
    denom = s**2 + wn_over_Q * s + wn2

    assert sp.simplify(H_BP - (-a * (1 - b) * (s / (R1 * C1))) / denom) == 0
    # Reference check for HPF/LPF relation noted in explanation
    assert sp.simplify(H_HP - (-s * R1 * C1) * H_BP) == 0
    assert sp.simplify(H_LP - (-1 / (s * R2 * C2)) * H_BP) == 0

    wn = sp.sqrt(wn2)
    Q_expr = sp.simplify(wn / wn_over_Q)

    # BPF peak gain at s = j*wn:
    H_BP_peak = sp.simplify(H_BP.subs(s, sp.I * wn))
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

    # Solve R6 from wn^2 = (R6/R3)/(R1*R2*C1*C2)
    R6_sol = sp.solve(sp.Eq(wn2.subs(fixed), wn_target**2), R6)[0]
    assert R6_sol == sp.Integer(8000)

    # Solve R5 from wn/Q = a*b/(R1*C1)
    R5_sol = sp.solve(
        sp.Eq(wn_over_Q.subs({**fixed, R6: R6_sol}), wn_target / Q_target), R5
    )[0]
    assert R5_sol == sp.Integer(20000)

    subs_all = {**fixed, R5: R5_sol, R6: R6_sol}
    wn_chk = sp.simplify(wn.subs(subs_all))
    Q_chk = sp.simplify(Q_expr.subs(subs_all))
    peak_gain_chk = sp.Abs(sp.simplify(H_BP.subs(subs_all).subs(s, sp.I * wn_chk)))

    assert wn_chk == wn_target
    assert Q_chk == Q_target
    assert peak_gain_chk == sp.Integer(4)

    lines = [
        "=== Q4: KHN Biquad BPF H(s) & R5, R6 Design ===",
        "V_out = (1 + R6/R3)*(R5*Vin + R4*VX)/(R4+R5) - (R6/R3)*VY",
        "Let a = 1 + R6/R3, b = R4/(R4+R5), D(s) = s^2 + [a*b/(R1*C1)]*s + (R6/R3)/(R1*R2*C1*C2)",
        "H_BP(s) = V_X/V_in = -a*(1-b)*[s/(R1*C1)] / D(s)",
        "w_n = sqrt((R6/R3)/(R1*R2*C1*C2)), Q = [1/(a*b)]*sqrt((R6/R3)*(R1*C1)/(R2*C2))",
        "|H_BP(j*w_n)| = (1-b)/b = R5/R4",
        f"Fixed: C1=C2=10 pF, R1=R2=10 kOhm, R3=2 kOhm, R4=5 kOhm (R1*C1 = R2*C2 = 100 ns)",
        f"Solved (wn=20 Mrad/s, Q=2): R6 = {int(R6_sol)/1e3:.1f} kOhm, R5 = {int(R5_sol)/1e3:.1f} kOhm",
        f"Back-check: wn = {int(wn_chk)/1e6:.1f} Mrad/s, Q = {int(Q_chk)}, |H_BP(j*wn)| = {int(peak_gain_chk)} V/V",
        "ALL Q4 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
