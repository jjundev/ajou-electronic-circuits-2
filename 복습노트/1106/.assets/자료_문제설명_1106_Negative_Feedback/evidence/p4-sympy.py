# -*- coding: utf-8 -*-
"""
Independent Blind Solver Verification Script for 1106 p4 (2023-1_기말-Q1)
Reads ONLY sealed/problems.json (p4) and fig-Q1.png.
"""

import sympy as sp


def verify_part1():
    print("=" * 72)
    print("PART (1): Circuit (a) - Cascode with NMOS M3 branch (lambda = 0)")
    print("=" * 72)
    print("Topology read from fig-Q1.png (a):")
    print("  M1: NMOS, G = G (via R_G from V_in), S = GND, D = X")
    print("  M2: NMOS, G = V_b1 (AC GND), S = X, D = V_out")
    print("  M3: NMOS, G = V_b2 (AC GND), D = V_DD (AC GND), S = X")
    print("  M4: PMOS (diode-connected), S = V_DD (AC GND), G = D = V_out")
    print("Assumptions: lambda = 0 (r_o = inf), body effect neglected (gamma = 0)")

    s = sp.symbols("s")
    V_in = sp.symbols("V_in")
    R_G = sp.symbols("R_G", positive=True)
    g_m1, g_m2, g_m3, g_m4 = sp.symbols("g_m1 g_m2 g_m3 g_m4", positive=True)

    C_GS1, C_GD1, C_DB1 = sp.symbols("C_GS1 C_GD1 C_DB1", positive=True)
    C_GS2, C_SB2, C_GD2, C_DB2 = sp.symbols("C_GS2 C_SB2 C_GD2 C_DB2", positive=True)
    C_GS3, C_SB3 = sp.symbols("C_GS3 C_SB3", positive=True)
    C_GS4, C_DB4 = sp.symbols("C_GS4 C_DB4", positive=True)

    # Grounded capacitances at nodes G, X, out
    C_G_gnd = C_GS1
    C_X_gnd = C_DB1 + C_GS2 + C_SB2 + C_GS3 + C_SB3
    C_out_gnd = C_GD2 + C_DB2 + C_GS4 + C_DB4

    # Exact KCL equations for [V_G, V_X, V_out]
    # Node G: (V_G - V_in)/R_G + s*C_G_gnd*V_G + s*C_GD1*(V_G - V_X) = 0
    # Node X: g_m1*V_G + (g_m2 + g_m3)*V_X + s*C_X_gnd*V_X + s*C_GD1*(V_X - V_G) = 0
    # Node out: -g_m2*V_X + g_m4*V_out + s*C_out_gnd*V_out = 0
    Y = sp.Matrix([
        [1 / R_G + s * (C_G_gnd + C_GD1), -s * C_GD1, 0],
        [g_m1 - s * C_GD1, (g_m2 + g_m3) + s * (C_X_gnd + C_GD1), 0],
        [0, -g_m2, g_m4 + s * C_out_gnd],
    ])
    rhs = sp.Matrix([V_in / R_G, 0, 0])
    sol = sp.simplify(Y.LUsolve(rhs))
    V_G_sol, V_X_sol, V_out_sol = sol[0], sol[1], sol[2]

    # Verify KCL residuals
    res_G = sp.simplify((V_G_sol - V_in) / R_G + s * C_G_gnd * V_G_sol + s * C_GD1 * (V_G_sol - V_X_sol))
    res_X = sp.simplify(g_m1 * V_G_sol + (g_m2 + g_m3) * V_X_sol + s * C_X_gnd * V_X_sol + s * C_GD1 * (V_X_sol - V_G_sol))
    res_out = sp.simplify(-g_m2 * V_X_sol + g_m4 * V_out_sol + s * C_out_gnd * V_out_sol)
    assert res_G == 0 and res_X == 0 and res_out == 0, (res_G, res_X, res_out)

    # Low-frequency gains
    Av_GX_dc = sp.simplify((V_X_sol / V_G_sol).subs(s, 0))
    Av0_dc = sp.simplify((V_out_sol / V_in).subs(s, 0))
    assert sp.simplify(Av_GX_dc - (-g_m1 / (g_m2 + g_m3))) == 0
    assert sp.simplify(Av0_dc - (-g_m1 * g_m2 / ((g_m2 + g_m3) * g_m4))) == 0

    # Miller's theorem on C_GD1
    C_M_in = sp.simplify(C_GD1 * (1 - Av_GX_dc))
    C_M_X = sp.simplify(C_GD1 * (1 - 1 / Av_GX_dc))

    C_G_miller = C_G_gnd + C_M_in
    C_X_miller = C_X_gnd + C_M_X
    R_X = 1 / (g_m2 + g_m3)
    R_out = 1 / g_m4

    wp_in = sp.simplify(1 / (R_G * C_G_miller))
    wp_X = sp.simplify(1 / (R_X * C_X_miller))
    wp_out = sp.simplify(1 / (R_out * C_out_gnd))

    # Verify output stage factor is exact
    H_X_to_out_exact = sp.simplify(V_out_sol / V_X_sol)
    H_X_to_out_miller = sp.simplify((g_m2 / g_m4) / (1 + s / wp_out))
    assert sp.simplify(H_X_to_out_exact - H_X_to_out_miller) == 0

    # Compare exact (G, X) denominator vs Miller denominator
    H_in_to_X_exact = sp.factor(sp.simplify(V_X_sol / V_in))
    num_GX, den_GX = sp.fraction(H_in_to_X_exact)
    den_GX_poly = sp.Poly(sp.expand(den_GX / den_GX.subs(s, 0)), s)
    b1_exact = sp.simplify(den_GX_poly.nth(1))
    b2_exact = sp.simplify(den_GX_poly.nth(2))

    b1_miller = sp.simplify(1 / wp_in + 1 / wp_X)
    b1_diff = sp.simplify(b1_miller - b1_exact)
    assert sp.simplify(b1_diff - C_GD1 / g_m1) == 0

    print(f"\nR_X = {R_X},  R_out = {R_out}")
    print(f"A_v,GX(0) = V_X/V_G(0) = {Av_GX_dc}")
    print(f"A_v0(0) = V_out/V_in(0) = {Av0_dc}")
    print(f"\nMiller-split C_GD1:")
    print(f"  C_M,G = {C_M_in}")
    print(f"  C_M,X = {C_M_X}")
    print(f"\nMiller Poles (gamma = 0):")
    print(f"  w_p,in  (node G)   = {wp_in}")
    print(f"  w_p,X   (node X)   = {wp_X}")
    print(f"  w_p,out (node out) = {wp_out}")
    print(f"\nExact KCL cross-checks:")
    print(f"  Exact V_out/V_X(s) matches (g_m2/g_m4)/(1 + s/w_p,out): PASS (diff = 0)")
    print(f"  Exact V_X/V_in(s) = {H_in_to_X_exact}")
    print(f"  b1_miller - b1_exact = {b1_diff} (expected C_GD1/g_m1)")
    print(f"  b2_exact = {sp.factor(b2_exact)}")

    # Numerical check with realistic CMOS values
    subs_num = {
        R_G: 10e3,
        g_m1: 2e-3, g_m2: 2e-3, g_m3: 1e-3, g_m4: 1.5e-3,
        C_GS1: 50e-15, C_GD1: 10e-15, C_DB1: 15e-15,
        C_GS2: 50e-15, C_SB2: 15e-15, C_GD2: 10e-15, C_DB2: 15e-15,
        C_GS3: 30e-15, C_SB3: 10e-15,
        C_GS4: 40e-15, C_DB4: 15e-15,
    }
    wp_in_val = float(wp_in.subs(subs_num))
    wp_X_val = float(wp_X.subs(subs_num))
    wp_out_val = float(wp_out.subs(subs_num))
    b1_ex_val = float(b1_exact.subs(subs_num))
    b2_ex_val = float(b2_exact.subs(subs_num))
    # Exact quadratic roots for (G, X)
    disc = b1_ex_val**2 - 4 * b2_ex_val
    p1_ex_val = (b1_ex_val - disc**0.5) / (2 * b2_ex_val)
    p2_ex_val = (b1_ex_val + disc**0.5) / (2 * b2_ex_val)
    # Wait: roots of 1 + b1*s + b2*s^2 = 0 have magnitudes w1, w2 satisfying 1/w1 + 1/w2 = b1, 1/(w1*w2) = b2
    w1_ex_val = 2.0 / (b1_ex_val + disc**0.5)
    w2_ex_val = 2.0 / (b1_ex_val - disc**0.5)
    print(f"\nNumerical check (sample values):")
    print(f"  Miller: w_p,in = {wp_in_val:.6e} rad/s, w_p,X = {wp_X_val:.6e} rad/s, w_p,out = {wp_out_val:.6e} rad/s")
    print(f"  Exact (G,X) poles: w1 = {w1_ex_val:.6e} rad/s, w2 = {w2_ex_val:.6e} rad/s, w_p,out = {wp_out_val:.6e} rad/s")


def verify_part2():
    print("\n" + "=" * 72)
    print("PART (2): Circuit (b) - Differential Amplifier (lambda != 0)")
    print("=" * 72)
    print("Topology read from fig-Q1.png (b):")
    print("  M_SS: NMOS tail, G = V_b2 (AC GND), S = GND, D = tail")
    print("  M1, M2: NMOS diff pair, G = G1/G2 (via R_S from V_in1/V_in2), S = tail, D = out1/out2")
    print("  M3, M4: NMOS active load, G = V_DD (AC GND), D = V_DD (AC GND), S = out1/out2")
    print("  M5, M6: PMOS current-source load, G = V_b1 (AC GND), S = V_DD (AC GND), D = out1/out2")
    print("Assumptions: lambda != 0 (r_o1, r_o3, r_o5 finite), symmetric halves, body effect neglected (gamma = 0)")

    s = sp.symbols("s")
    V_in = sp.symbols("V_in")
    R_S = sp.symbols("R_S", positive=True)
    g_m1, g_m3 = sp.symbols("g_m1 g_m3", positive=True)
    r_o1, r_o3, r_o5 = sp.symbols("r_o1 r_o3 r_o5", positive=True)
    Y_tail = sp.symbols("Y_tail")

    C_GS1, C_GD1, C_DB1, C_SB1 = sp.symbols("C_GS1 C_GD1 C_DB1 C_SB1", positive=True)
    C_GS3, C_SB3 = sp.symbols("C_GS3 C_SB3", positive=True)
    C_GD5, C_DB5 = sp.symbols("C_GD5 C_DB5", positive=True)

    # ------------------------------------------------------------------
    # Step A: Half-circuit KCL & Full 5-node differential proof
    # ------------------------------------------------------------------
    G_out = g_m3 + 1 / r_o1 + 1 / r_o3 + 1 / r_o5
    R_out = 1 / G_out

    V_G1, V_G2, V_tail, V_out1, V_out2 = sp.symbols("V_G1 V_G2 V_tail V_out1 V_out2")
    V_in1 = V_in / 2
    V_in2 = -V_in / 2

    C_out_gnd = C_DB1 + C_GS3 + C_SB3 + C_GD5 + C_DB5
    G_35 = g_m3 + 1 / r_o3 + 1 / r_o5

    # Solve 2x2 half-circuit KCL with V_tail = 0:
    eq_hc_G = (V_G1 - V_in1) / R_S + s * C_GS1 * V_G1 + s * C_GD1 * (V_G1 - V_out1)
    eq_hc_out = g_m1 * V_G1 + (G_out + s * C_out_gnd) * V_out1 + s * C_GD1 * (V_out1 - V_G1)
    hc_sol = sp.solve([eq_hc_G, eq_hc_out], [V_G1, V_out1])
    V_G_hc = sp.simplify(hc_sol[V_G1])
    V_out_hc = sp.simplify(hc_sol[V_out1])
    H_hc_exact = sp.simplify(V_out_hc / V_in1)

    # Full 5-node KCL equations (matched halves: M2=M1, M4=M3, M6=M5)
    I_d1 = g_m1 * (V_G1 - V_tail) + (V_out1 - V_tail) / r_o1
    I_d2 = g_m1 * (V_G2 - V_tail) + (V_out2 - V_tail) / r_o1

    eq_G1 = (V_G1 - V_in1) / R_S + s * C_GS1 * (V_G1 - V_tail) + s * C_GD1 * (V_G1 - V_out1)
    eq_G2 = (V_G2 - V_in2) / R_S + s * C_GS1 * (V_G2 - V_tail) + s * C_GD1 * (V_G2 - V_out2)
    eq_tail = -I_d1 - I_d2 + s * C_GS1 * (V_tail - V_G1) + s * C_GS1 * (V_tail - V_G2) + (Y_tail + 2 * s * C_SB1) * V_tail
    eq_out1 = I_d1 + (G_35 + s * C_out_gnd) * V_out1 + s * C_GD1 * (V_out1 - V_G1)
    eq_out2 = I_d2 + (G_35 + s * C_out_gnd) * V_out2 + s * C_GD1 * (V_out2 - V_G2)

    ans_5node = {V_G1: V_G_hc, V_G2: -V_G_hc, V_tail: 0, V_out1: V_out_hc, V_out2: -V_out_hc}
    for name, eq in [("G1", eq_G1), ("G2", eq_G2), ("tail", eq_tail), ("out1", eq_out1), ("out2", eq_out2)]:
        res = sp.simplify(eq.subs(ans_5node))
        assert res == 0, f"5-node KCL residual nonzero at {name}: {res}"

    H_full_exact = sp.simplify((ans_5node[V_out1] - ans_5node[V_out2]) / V_in)
    assert sp.simplify(H_full_exact - H_hc_exact) == 0, "Full circuit != half-circuit!"
    print("\nFull 5-node differential proof:")
    print("  All 5 KCL equations satisfied identically with V_tail == 0, V_G2 == -V_G1, V_out2 == -V_out1: PASS")
    print("  (V_out1 - V_out2)/V_in == V_out1/V_in1 (half-circuit): PASS")

    # Verify half-circuit KCL residuals
    res_hc_G = sp.simplify(eq_hc_G.subs(hc_sol))
    res_hc_out = sp.simplify(eq_hc_out.subs(hc_sol))
    assert res_hc_G == 0 and res_hc_out == 0

    # DC Gain
    Av0 = sp.simplify(H_hc_exact.subs(s, 0))
    assert sp.simplify(Av0 - (-g_m1 * R_out)) == 0

    # Miller splitting of C_GD1
    C_M_in = sp.simplify(C_GD1 * (1 - Av0))
    C_M_out = sp.simplify(C_GD1 * (1 - 1 / Av0))

    C_in_miller = C_GS1 + C_M_in
    C_out_miller = C_out_gnd + C_M_out

    wp_in = sp.simplify(1 / (R_S * C_in_miller))
    wp_out = sp.simplify(1 / (R_out * C_out_miller))

    H_miller = sp.simplify(Av0 / ((1 + s / wp_in) * (1 + s / wp_out)))

    # Check exact transfer function canonical form
    num_ex, den_ex = sp.fraction(sp.factor(H_hc_exact))
    den_ex_norm = sp.Poly(sp.expand(den_ex / den_ex.subs(s, 0)), s)
    num_ex_norm = sp.Poly(sp.expand(num_ex / den_ex.subs(s, 0)), s)

    b1_exact = sp.simplify(den_ex_norm.nth(1))
    b2_exact = sp.simplify(den_ex_norm.nth(2))
    expected_b1_exact = R_S * (C_GS1 + C_GD1 * (1 + g_m1 * R_out)) + R_out * (C_out_gnd + C_GD1)
    expected_b2_exact = R_S * R_out * (C_GS1 * C_out_gnd + C_GS1 * C_GD1 + C_out_gnd * C_GD1)
    assert sp.simplify(b1_exact - expected_b1_exact) == 0
    assert sp.simplify(b2_exact - expected_b2_exact) == 0

    # Check zero in exact transfer function
    z_exact = sp.solve(num_ex_norm.as_expr(), s)[0]
    assert sp.simplify(z_exact - g_m1 / C_GD1) == 0

    # Compare Miller b1 vs exact b1
    b1_miller = sp.simplify(1 / wp_in + 1 / wp_out)
    b1_diff = sp.simplify(b1_miller - b1_exact)
    assert sp.simplify(b1_diff - C_GD1 / g_m1) == 0

    print(f"\nHalf-circuit output resistance:")
    print(f"  R_out = r_o1 || r_o3 || r_o5 || (1/g_m3) = {R_out}")
    print(f"  A_v0 = V_out/V_in(0) = {Av0}")
    print(f"\nMiller-split C_GD1:")
    print(f"  C_M,in  = {C_M_in}")
    print(f"  C_M,out = {C_M_out}")
    print(f"\nMiller Poles (gamma = 0):")
    print(f"  w_p,in  = {wp_in}")
    print(f"  w_p,out = {wp_out}")
    print(f"\nTransfer Function (Miller theorem):")
    print(f"  H_Miller(s) = A_v0 / ((1 + s/w_p,in)*(1 + s/w_p,out))")
    print(f"              = {H_miller}")
    print(f"\nExact Transfer Function (direct KCL, including RHP zero):")
    print(f"  H_exact(s) = ({Av0} * (1 - s*C_GD1/g_m1)) / (1 + b1*s + b2*s^2)")
    print(f"  where b1 = {b1_exact}")
    print(f"        b2 = {b2_exact}")
    print(f"  RHP zero s_z = {z_exact}")
    print(f"  b1_miller - b1_exact = {b1_diff} (expected C_GD1/g_m1)")

    # Numerical sanity check
    subs_num = {
        R_S: 10e3,
        g_m1: 2e-3, g_m3: 0.8e-3,
        r_o1: 20e3, r_o3: 20e3, r_o5: 25e3,
        C_GS1: 50e-15, C_GD1: 10e-15, C_DB1: 15e-15,
        C_GS3: 30e-15, C_SB3: 10e-15,
        C_GD5: 12e-15, C_DB5: 15e-15,
    }
    R_out_val = float(R_out.subs(subs_num))
    Av0_val = float(Av0.subs(subs_num))
    wp_in_val = float(wp_in.subs(subs_num))
    wp_out_val = float(wp_out.subs(subs_num))
    b1_ex_val = float(b1_exact.subs(subs_num))
    b2_ex_val = float(b2_exact.subs(subs_num))
    disc = b1_ex_val**2 - 4 * b2_ex_val
    w1_ex_val = 2.0 / (b1_ex_val + disc**0.5)
    w2_ex_val = 2.0 / (b1_ex_val - disc**0.5)
    wz_val = float(z_exact.subs(subs_num))

    # Numerical KCL residual at s = j * 1e9 rad/s
    s_test = 1j * 1e9
    H_ex_at_test = complex(H_hc_exact.subs(subs_num).subs(s, s_test))
    V_in1_num = 0.5
    V_out1_num = H_ex_at_test * V_in1_num
    # Recompute V_G1 from eq_hc_out:
    G_out_val = 1.0 / R_out_val
    C_out_gnd_val = float(C_out_gnd.subs(subs_num))
    C_GD1_val = subs_num[C_GD1]
    C_GS1_val = subs_num[C_GS1]
    V_G1_num = -((G_out_val + s_test * (C_out_gnd_val + C_GD1_val)) * V_out1_num) / (subs_num[g_m1] - s_test * C_GD1_val)
    res_num_G = abs((V_G1_num - V_in1_num) / subs_num[R_S] + s_test * C_GS1_val * V_G1_num + s_test * C_GD1_val * (V_G1_num - V_out1_num))
    res_num_out = abs(subs_num[g_m1] * V_G1_num + (G_out_val + s_test * C_out_gnd_val) * V_out1_num + s_test * C_GD1_val * (V_out1_num - V_G1_num))

    print(f"\nNumerical check (sample values):")
    print(f"  R_out = {R_out_val:.4f} ohm,  A_v0 = {Av0_val:.6f} V/V")
    print(f"  Miller: w_p,in = {wp_in_val:.6e} rad/s,  w_p,out = {wp_out_val:.6e} rad/s")
    print(f"  Exact:  w_p1   = {w1_ex_val:.6e} rad/s,  w_p2    = {w2_ex_val:.6e} rad/s,  w_z = {wz_val:.6e} rad/s")
    print(f"  KCL residual at s=1j*1e9: res_G = {res_num_G:.3e}, res_out = {res_num_out:.3e}")
    assert res_num_G < 1e-12 and res_num_out < 1e-12

    print("\nALL SYMBOLIC AND NUMERICAL CHECKS PASSED.")


if __name__ == "__main__":
    verify_part1()
    verify_part2()
