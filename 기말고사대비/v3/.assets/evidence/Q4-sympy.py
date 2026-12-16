#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q4 (P15.32 + P15.30 Tow-Thomas LPF + Sensitivity)."""

import math
import sympy as sp


def main():
    s, R1, R2, R3, R4, C1, C2, Vin = sp.symbols(
        "s R_1 R_2 R_3 R_4 C_1 C_2 V_in", positive=True
    )
    Vout, VY = sp.symbols("V_out V_Y")

    print("=== Q4(1): Tow-Thomas LPF Transfer Function & All-Element Sensitivities ===")
    # Virtual ground KCL at Op-amp A (-): Vin/R1 + Vout/R3 + Vout*s*C1 + (-VY)/R4 = 0
    # Virtual ground KCL at Op-amp B (-): Vout/R2 + VY*s*C2 = 0  => Vout = -s*R2*C2*VY
    eqA = sp.Eq(Vin / R1 + Vout / R3 + Vout * s * C1 - VY / R4, 0)
    eqB = sp.Eq(Vout / R2 + VY * s * C2, 0)
    sol = sp.solve([eqA, eqB], [Vout, VY])
    HLP = sp.simplify(sol[VY] / Vin)

    # Standard form: (R4/R1) * wn^2 / (s^2 + (wn/Q)*s + wn^2)
    wn = 1 / sp.sqrt(R2 * R4 * C1 * C2)
    Q = R3 * sp.sqrt(C1 / (R2 * R4 * C2))
    H0 = R4 / R1
    HLP_std = sp.simplify(H0 * wn**2 / (s**2 + (wn / Q) * s + wn**2))
    assert sp.simplify(HLP - HLP_std) == 0, f"HLP mismatch: {HLP}"
    print(f"H_LP(s) = {HLP}")
    print(f"omega_n = {wn}, Q = {Q}, H_LP(0) = {H0}")

    # Sensitivities S_x^y = (x/y) * dy/dx
    elems = [R1, R2, R3, R4, C1, C2]
    print("\nSensitivities:")
    for x in elems:
        s_wn = sp.simplify((x / wn) * sp.diff(wn, x))
        s_Q = sp.simplify((x / Q) * sp.diff(Q, x))
        s_H0 = sp.simplify((x / H0) * sp.diff(H0, x))
        print(f"  x = {str(x):4s}: S_x^wn = {str(s_wn):5s}, S_x^Q = {str(s_Q):5s}, S_x^H0 = {str(s_H0):5s}")
        assert abs(float(s_wn)) <= 0.5
        assert abs(float(s_Q)) <= 1.0

    print("\n=== Q4(2): 10 MHz, 1 dB Peaking, DC Gain = 2 Design (P15.32) ===")
    fn = 10e6
    wn_v = 2.0 * math.pi * fn
    Mp = 10.0 ** (1.0 / 20.0)
    # For 2nd-order LPF (Q > 1/sqrt(2)), peak magnitude ratio Mp = Q^2 / sqrt(Q^2 - 1/4)
    # Wait: let's double-check exact peaking formula!
    # |H(jw)/H(0)|^2 = 1 / ((1 - u)^2 + u/Q^2), u = (w/wn)^2
    # Minimize f(u) = (1 - u)^2 + u/Q^2 => f'(u) = -2(1-u) + 1/Q^2 = 0 => u_p = 1 - 1/(2Q^2)
    # f(u_p) = (1/(2Q^2))^2 + (1 - 1/(2Q^2))/Q^2 = 1/Q^2 - 1/(4Q^4) = (4Q^2 - 1)/(4Q^4)
    # => Mp = 1 / sqrt(f(u_p)) = 2*Q^2 / sqrt(4*Q^2 - 1) = Q^2 / sqrt(Q^2 - 1/4)!
    Qs = sp.Symbol("Q_s", positive=True)
    u = sp.Symbol("u", positive=True)
    denom = (1 - u) ** 2 + u / Qs**2
    up = sp.solve(sp.diff(denom, u), u)[0]
    Mp_sym = sp.simplify(1 / sp.sqrt(denom.subs(u, up)))
    assert sp.simplify(Mp_sym - Qs**2 / sp.sqrt(Qs**2 - sp.Rational(1, 4))) == 0

    # Solve Mp_sym = Mp for Q > 1/sqrt(2)
    # Q^4 - Mp^2 * Q^2 + Mp^2 / 4 = 0 => Q^2 = (Mp^2 + Mp*sqrt(Mp^2 - 1)) / 2
    Q2_val = (Mp**2 + Mp * math.sqrt(Mp**2 - 1.0)) / 2.0
    Q_val = math.sqrt(Q2_val)
    # Verify back
    Mp_check_dB = 20.0 * math.log10(Q_val**2 / math.sqrt(Q_val**2 - 0.25))
    assert abs(Mp_check_dB - 1.0) < 1e-12

    R3_v = 1000.0
    # R2 = R4, C1 = C2 => Q = R3 / R2 => R2 = R4 = R3 / Q
    R2_v = R3_v / Q_val
    R4_v = R2_v
    # wn = 1 / (R2 * C1) => C1 = C2 = 1 / (wn * R2)
    C1_v = 1.0 / (wn_v * R2_v)
    C2_v = C1_v
    # DC gain = R4 / R1 = 2 => R1 = R4 / 2
    R1_v = R4_v / 2.0

    # Peak frequency and -3 dB frequency verification
    fp_v = fn * math.sqrt(1.0 - 1.0 / (2.0 * Q_val**2))
    # -3 dB: (1 - u)^2 + u/Q^2 = 2 => u^2 - (2 - 1/Q^2)u - 1 = 0
    b_3 = 2.0 - 1.0 / Q_val**2
    u_3dB = (b_3 + math.sqrt(b_3**2 + 4.0)) / 2.0
    f3dB_v = fn * math.sqrt(u_3dB)

    print(f"Mp = {Mp:.6f} (+{Mp_check_dB:.4f} dB) => Q = {Q_val:.6f}")
    print(f"R_3 = {R3_v:.1f} Ohm (given)")
    print(f"R_2 = R_4 = {R2_v:.2f} Ohm ({R2_v/1e3:.4f} kOhm)")
    print(f"C_1 = C_2 = {C1_v*1e12:.4f} pF")
    print(f"R_1 = {R1_v:.2f} Ohm")
    print(f"Check: f_n = {1/(2*math.pi*math.sqrt(R2_v*R4_v*C1_v*C2_v))/1e6:.4f} MHz")
    print(f"Check: Q = {R3_v*math.sqrt(C1_v/(R2_v*R4_v*C2_v)):.6f}")
    print(f"Check: |H_LP(0)| = {R4_v/R1_v:.4f}")
    print(f"Check: f_p = {fp_v/1e6:.3f} MHz, f_-3dB = {f3dB_v/1e6:.3f} MHz")
    print("ALL Q4 CHECKS PASSED.")


if __name__ == "__main__":
    main()
