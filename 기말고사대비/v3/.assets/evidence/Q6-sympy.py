#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q6 (P11.29 + P11.33 fT paradox & Q=1/sqrt(2) boundary)."""

import sympy as sp


def main():
    mu, Cox, W, L, Vov, ID = sp.symbols("mu_n C_ox W L V_ov I_D", positive=True)

    print("=== Q6(1): MOSFET fT Paradox (P11.29) & L -> 2L Scaling (P11.33) ===")
    CGS = sp.Rational(2, 3) * W * L * Cox
    gm_A = mu * Cox * (W / L) * Vov
    gm_B = 2 * ID / Vov
    ID_sat = sp.Rational(1, 2) * mu * Cox * (W / L) * Vov**2

    wT_A = sp.simplify(gm_A / CGS)
    wT_B = sp.simplify(gm_B / CGS)
    assert wT_A == sp.Rational(3, 2) * mu * Vov / L**2
    assert wT_B == 3 * ID / (W * L * Cox * Vov)
    # Consistency check when substituting ID_sat into wT_B
    assert sp.simplify(wT_B.subs(ID, ID_sat) - wT_A) == 0

    # Scaling when ID is held constant and Vov increases: W must shrink as 1/Vov^2 => CGS ~ 1/Vov^2
    W_constID = sp.solve(sp.Eq(ID, ID_sat), W)[0]
    wT_constID = sp.simplify(wT_B.subs(W, W_constID))
    assert sp.simplify(wT_constID - wT_A) == 0
    print(f"Form A (Vov, L):       2*pi*f_T = {wT_A}")
    print(f"Form B (ID, W, L, Vov): 2*pi*f_T = {wT_B}")
    print(f"Substituting ID = (1/2)mu*Cox*(W/L)*Vov^2 recovers Form A identically!")

    # P11.33: L -> 2L while keeping ID and Vov constant
    # ID = (1/2)*mu*Cox*(W/L)*Vov^2 => W/L constant => W' = 2*W
    W_new = 2 * W
    L_new = 2 * L
    ID_new = sp.Rational(1, 2) * mu * Cox * (W_new / L_new) * Vov**2
    assert sp.simplify(ID_new - ID_sat) == 0
    wT_new = sp.simplify(wT_A.subs({W: W_new, L: L_new}))
    ratio_fT = sp.simplify(wT_new / wT_A)
    assert ratio_fT == sp.Rational(1, 4)
    # Also check via gm and CGS: gm unchanged, CGS -> 4*CGS => fT -> fT/4!
    gm_ratio = sp.simplify(gm_A.subs({W: W_new, L: L_new}) / gm_A)
    CGS_ratio = sp.simplify(CGS.subs({W: W_new, L: L_new}) / CGS)
    assert gm_ratio == 1 and CGS_ratio == 4
    print(f"P11.33 (L -> 2L, const Vov & ID): W' = 2W, gm'/gm = {gm_ratio}, CGS'/CGS = {CGS_ratio}, fT'/fT = {ratio_fT}")

    print("\n=== Q6(2): CS RHP Zero & 2nd-Order LPF Q=1/sqrt(2) Peaking Boundary ===")
    # 2nd-order LPF |H(jw)|^2 = gamma^2 / ((wn^2 - w^2)^2 + (wn*w/Q)^2)
    w, wn, Q = sp.symbols("w w_n Q", positive=True)
    D = (wn**2 - w**2) ** 2 + (wn * w / Q) ** 2
    dD_dw = sp.factor(sp.diff(D, w))
    # dD/dw = 2*w * (2*w^2 - wn^2*(2 - 1/Q^2))
    # Nonzero extremum exists at w_p > 0 iff 2 - 1/Q^2 > 0 <=> Q > 1/sqrt(2)!
    wp_sq = sp.solve(sp.Eq(dD_dw / (2 * w), 0), w**2)[0]
    assert sp.simplify(wp_sq - wn**2 * (1 - 1 / (2 * Q**2))) == 0
    # At Q = 1/sqrt(2), wp_sq = 0 and |H(jw)|^2 = |H(0)|^2 / (1 + (w/wn)^4) (maximally flat Butterworth!)
    D_butt = sp.simplify(D.subs(Q, 1 / sp.sqrt(2)))
    assert sp.simplify(D_butt - (wn**4 + w**4)) == 0
    print(f"d(|denom|^2)/dw = {dD_dw}")
    print(f"Peak exists (w_p > 0) iff Q > 1/sqrt(2); w_p^2 = {wp_sq}")
    print(f"At Q = 1/sqrt(2): |denom|^2 = {D_butt} (2nd-order Butterworth maximally flat, pole angle = 45 deg)")
    print("ALL Q6 CHECKS PASSED.")


if __name__ == "__main__":
    main()
