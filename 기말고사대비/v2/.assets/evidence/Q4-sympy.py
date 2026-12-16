#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q4 (KHN Biquad 3-output H(s) + constrained P15.25 design)."""
import math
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

    assert sp.simplify(H_HP - a * (1 - b) * s**2 / denom) == 0
    assert sp.simplify(H_BP - (-a * (1 - b) * (s / (R1 * C1))) / denom) == 0
    assert sp.simplify(H_LP - a * (1 - b) / (R1 * R2 * C1 * C2) / denom) == 0

    wn = sp.sqrt(wn2)
    Q_expr = sp.simplify(wn / wn_over_Q)

    # BPF peak gain at s = j*wn:
    H_BP_peak = sp.simplify(H_BP.subs(s, sp.I * wn))
    assert sp.simplify(H_BP_peak + R5 / R4) == 0

    # Express |H_BP(j*wn)| in terms of R3, R6, Q (when R1*C1 = R2*C2):
    # b = sqrt(R6/R3) / (a*Q) (for R1*C1=R2*C2) => (1-b)/b = a*Q/sqrt(R6/R3) - 1
    Q_sym = sp.Symbol("Q", positive=True)
    # General relation: b = wn / (Q * a / (R1*C1)) = (R1*C1*wn)/(a*Q) = sqrt((R6/R3)*(R1*C1)/(R2*C2)) / (a*Q)
    # When R1=R2, C1=C2, R6=R3 => a=2, sqrt(R6/R3)=1 => b = 1/(2Q), |H_BP(j*wn)| = (1-b)/b = 2Q - 1

    # --- Part (2) Design: fn = 2 MHz, Q = 2, R6=R3, R1=R2, C1=C2 ---
    # Constraints: 10 pF < C < 1 nF, 1 kOhm < R < 50 kOhm
    fn_target = 2e6
    wn_target = 2 * math.pi * fn_target
    Q_target = 2.0

    C_des = 20e-12  # 20 pF (strictly in 10 pF < C < 1 nF)
    R1_des = 1.0 / (wn_target * C_des)  # 3.97887 kOhm
    R2_des = R1_des
    R3_des = 10e3
    R6_des = 10e3
    # a = 2 => b = 1/(a*Q) = 1/4 => R5 = 3*R4
    R4_des = 5e3
    R5_des = 15e3

    assert 10e-12 < C_des < 1e-9
    for rval in [R1_des, R2_des, R3_des, R4_des, R5_des, R6_des]:
        assert 1e3 < rval < 50e3

    subs_des = {
        R1: R1_des, R2: R2_des, R3: R3_des, R4: R4_des, R5: R5_des, R6: R6_des,
        C1: C_des, C2: C_des,
    }
    fn_chk = float(wn.subs(subs_des)) / (2 * math.pi)
    Q_chk = float(Q_expr.subs(subs_des))
    gain_bp_chk = abs(complex(H_BP.subs(subs_des).subs(s, 1j * 2 * math.pi * fn_chk)))
    bw_chk = fn_chk / Q_chk

    # Verify -3 dB edges directly
    f1 = fn_chk * (-1 / (2 * Q_chk) + math.sqrt(1 + 1 / (4 * Q_chk**2)))
    f2 = fn_chk * (1 / (2 * Q_chk) + math.sqrt(1 + 1 / (4 * Q_chk**2)))
    g1 = abs(complex(H_BP.subs(subs_des).subs(s, 1j * 2 * math.pi * f1)))
    g2 = abs(complex(H_BP.subs(subs_des).subs(s, 1j * 2 * math.pi * f2)))
    assert abs(fn_chk - fn_target) < 1e-6
    assert abs(Q_chk - Q_target) < 1e-12
    assert abs(gain_bp_chk - 3.0) < 1e-12
    assert abs(g1 / gain_bp_chk - 1 / math.sqrt(2)) < 1e-12
    assert abs(g2 / gain_bp_chk - 1 / math.sqrt(2)) < 1e-12
    assert abs((f2 - f1) - 1e6) < 1e-6

    lines = [
        "=== Q4: KHN Biquad 3-Output H(s) & Constrained BPF Design (P15.25) ===",
        "V_out = (1 + R6/R3)*(R5*Vin + R4*VX)/(R4+R5) - (R6/R3)*VY",
        "Let a = 1 + R6/R3, b = R4/(R4+R5), D(s) = s^2 + [a*b/(R1*C1)]*s + (R6/R3)/(R1*R2*C1*C2)",
        "H_HP(s) = a*(1-b)*s^2 / D(s)",
        "H_BP(s) = -a*(1-b)*[s/(R1*C1)] / D(s)",
        "H_LP(s) = a*(1-b)/(R1*R2*C1*C2) / D(s)",
        "w_n = sqrt((R6/R3)/(R1*R2*C1*C2)), Q = [1/(a*b)]*sqrt((R6/R3)*(R1*C1)/(R2*C2))",
        "|H_BP(j*w_n)| = (1-b)/b = R5/R4 = a*Q*sqrt((R2*C2)/(R1*C1*R6/R3)) - 1  (coupled to Q!)",
        "For R1=R2, C1=C2, R6=R3: a=2, |H_BP(j*w_n)| = 2Q - 1",
        f"Design (fn=2 MHz, Q=2): C1=C2={C_des*1e12:.1f} pF, R1=R2={R1_des/1e3:.3f} kOhm, R3=R6={R3_des/1e3:.1f} kOhm, R4={R4_des/1e3:.1f} kOhm, R5={R5_des/1e3:.1f} kOhm",
        f"Back-check: fn={fn_chk/1e6:.6f} MHz, Q={Q_chk:.6f}, |H_BP(j*wn)|={gain_bp_chk:.6f}, BW_f={bw_chk/1e6:.6f} MHz (f1={f1/1e6:.4f}, f2={f2/1e6:.4f} MHz)",
        "ALL Q4 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
