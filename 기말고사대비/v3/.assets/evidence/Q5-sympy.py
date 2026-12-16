#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q5 (P15.19 SK K=4 trap + E15.15 defective RLC)."""

import math
import sympy as sp


def main():
    s = sp.Symbol("s")
    R1, R2, C1, C2, K, Vin = sp.symbols("R_1 R_2 C_1 C_2 K V_in", positive=True)
    VX, VY, Vout = sp.symbols("V_X V_Y V_out")

    print("=== Q5(1): Sallen-Key LPF (P15.19: K=4, C1=C2, Q=4) ===")
    # Unit-node KCL verification for Fig 15.34 (Vout = K * VX):
    # Node X: (VX - VY)/R2 + VX*s*C2 = 0
    # Node Y: (VY - Vin)/R1 + (VY - VX)/R2 + (VY - Vout)*s*C1 = 0
    sol_sk = sp.solve(
        [
            sp.Eq(Vout, K * VX),
            sp.Eq((VX - VY) / R2 + VX * s * C2, 0),
            sp.Eq((VY - Vin) / R1 + (VY - VX) / R2 + (VY - Vout) * s * C1, 0),
        ],
        [VX, VY, Vout],
    )
    H_sk = sp.simplify(sol_sk[Vout] / Vin)
    # Extract standard wn and 1/Q
    den = sp.Poly(sp.denom(sp.together(H_sk)), s)
    a2, a1, a0 = den.all_coeffs()
    wn_sq = sp.simplify(a0 / a2)
    inv_Q = sp.simplify((a1 / a2) / sp.sqrt(wn_sq))
    inv_Q_expected = (
        sp.sqrt(R1 * C2 / (R2 * C1))
        + sp.sqrt(R2 * C2 / (R1 * C1))
        + (1 - K) * sp.sqrt(R1 * C1 / (R2 * C2))
    )
    assert sp.simplify(inv_Q - inv_Q_expected) == 0, f"1/Q mismatch: {inv_Q}"

    # Check C1 = C2 case
    inv_Q_eqC = sp.simplify(inv_Q.subs(C2, C1))
    # Should equal sqrt(R2/R1) + (2 - K)*sqrt(R1/R2)
    inv_Q_eqC_exp = sp.sqrt(R2 / R1) + (2 - K) * sp.sqrt(R1 / R2)
    assert sp.simplify(inv_Q_eqC - inv_Q_eqC_exp) == 0

    # Stability boundary for C1 = C2: inv_Q > 0 <=> 1/x + (2 - K)*x > 0
    # For K > 2: x^2 = R1/R2 < 1 / (K - 2)!!
    # For K = 4: stability requires R1/R2 < 1/2 = 0.5 (so symmetric R1/R2 = 1 oscillates, but R1/R2 < 0.5 is STABLE!)
    x = sp.Symbol("x", positive=True)  # x = sqrt(R1/R2)
    eq_x = sp.Eq(1 / x + (2 - 4) * x, sp.Rational(1, 4))
    x_sols = sp.solve(eq_x, x)
    assert len(x_sols) == 1
    x_exact = sp.simplify(x_sols[0])
    ratio_exact = sp.simplify(x_exact**2)
    x_val = float(x_exact)
    ratio_val = float(ratio_exact)

    # Verify Q(R1/R2 = ratio_val, K=4, C1=C2) == 4
    Q_check = float((1 / inv_Q_eqC).subs({K: 4, R1: ratio_val, R2: 1.0}))
    assert abs(Q_check - 4.0) < 1e-12

    # Compute exact sensitivity S_{R1}^Q = (R1/Q) * dQ/dR1 = -R1 * Q * d(1/Q)/dR1
    Q_sym = 1 / inv_Q_eqC
    S_R1_Q_sym = sp.simplify((R1 / Q_sym) * sp.diff(Q_sym, R1))
    # Expected: (Q/2) * (sqrt(R2/R1) - (2 - K)*sqrt(R1/R2)) = (Q/2)*(1/x + (K-2)*x)
    S_R1_Q_exp = (Q_sym / 2) * (sp.sqrt(R2 / R1) + (K - 2) * sp.sqrt(R1 / R2))
    assert sp.simplify(S_R1_Q_sym - S_R1_Q_exp) == 0, f"S_R1_Q mismatch: {S_R1_Q_sym}"

    S_R1_Q_exact = sp.simplify(S_R1_Q_sym.subs({K: 4, R1: ratio_exact, R2: 1}))
    S_R1_Q_val = float(S_R1_Q_exact)
    # Also check S_K^Q for comparison
    S_K_Q_sym = sp.simplify((K / Q_sym) * sp.diff(Q_sym, K))
    S_K_Q_val = float(S_K_Q_sym.subs({K: 4, R1: ratio_exact, R2: 1}))

    print(f"C1=C2: 1/Q = {inv_Q_eqC}")
    print(f"Stability condition for K=4: R1/R2 < 1/(K-2) = 0.5")
    print(f"Target Q=4: x = sqrt(R1/R2) = {x_exact} = {x_val:.6f}")
    print(f"Required ratio R1/R2 = {ratio_exact} = {ratio_val:.6f} (< 0.5 => STABLE!)")
    print(f"S_R1^Q = {S_R1_Q_exact} = {S_R1_Q_val:.4f} (huge vs Tow-Thomas <= 0.5!)")
    print(f"Bonus check: S_K^Q = {S_K_Q_val:.4f}")

    print("\n=== Q5(2): Defective Passive RLC LPF (E15.15, Fig 15.30 vs Fig 15.29) ===")
    L1 = sp.Symbol("L_1", positive=True)
    # Fig 15.30: Z_S = R1 || (s*L1), Z_P = 1/(s*C1)
    ZS_30 = (R1 * s * L1) / (R1 + s * L1)
    ZP_30 = 1 / (s * C1)
    H_30 = sp.simplify(ZP_30 / (ZS_30 + ZP_30))
    H_30_exp = (s * L1 + R1) / (R1 * L1 * C1 * s**2 + L1 * s + R1)
    assert sp.simplify(H_30 - H_30_exp) == 0, f"H_30 mismatch: {H_30}"

    # Standard Fig 15.29: Z_S = s*L1, Z_P = R1 || (1/(s*C1))
    ZS_29 = s * L1
    ZP_29 = R1 / (1 + s * R1 * C1)
    H_29 = sp.simplify(ZP_29 / (ZS_29 + ZP_29))
    H_29_exp = R1 / (R1 * L1 * C1 * s**2 + L1 * s + R1)
    assert sp.simplify(H_29 - H_29_exp) == 0

    # Zero of Fig 15.30
    z_30 = sp.solve(sp.numer(H_30), s)[0]
    assert z_30 == -R1 / L1
    # High-frequency asymptotics
    # H_30(s -> oo) ~ 1 / (s * R1 * C1) (-20 dB/dec, 1st-order RC!)
    # H_29(s -> oo) ~ 1 / (s^2 * L1 * C1) (-40 dB/dec, true 2nd-order!)
    hf_30 = sp.limit(s * H_30, s, sp.oo)
    hf_29 = sp.limit(s**2 * H_29, s, sp.oo)
    assert hf_30 == 1 / (R1 * C1)
    assert hf_29 == 1 / (L1 * C1)

    print(f"Fig 15.30 H(s) = {H_30}")
    print(f"Fig 15.29 H(s) = {H_29}")
    print(f"Identical denominator (same wn = 1/sqrt(L1*C1), same Q = R1*sqrt(C1/L1))!")
    print(f"Fig 15.30 has LHP zero at s_z = {z_30} (omega_z = R1/L1)")
    print(f"High-freq asymptote: Fig 15.30 ~ {hf_30}/s (-20 dB/dec) vs Fig 15.29 ~ {hf_29}/s^2 (-40 dB/dec)")
    print("ALL Q5 CHECKS PASSED.")


if __name__ == "__main__":
    main()
