#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q2 (P12.47 3-resistor V-C TIA, lambda > 0)."""

import sympy as sp


def par(a, b):
    return (a * b) / (a + b)


def main():
    gm1, gm2, rO1, rO2, RD1, R1, R2, RF = sp.symbols(
        "g_m1 g_m2 r_O1 r_O2 R_D1 R_1 R_2 R_F", positive=True
    )

    print("=== Q2: P12.47 3-resistor divider MOS V-C TIA (lambda > 0) ===")
    # 1. Feedback 2-port (Port 1 = v_out, Port 2 = node n2 = M1 source)
    # V-C feedback: senses voltage at v_out (Port 1), returns current at n2 (Port 2)
    # Return loading at input (n2): short Port 1 (v_out = 0)
    R_fb_in = RF + par(R1, R2)
    # Sense loading at output (v_out): short Port 2 (v_n2 = 0)
    R_fb_out = R1 + par(R2, RF)

    # Feedback factor K = i_2 / v_1 |_{v_2 = 0}
    # Apply v_1 at Port 1, short Port 2 (v_2 = 0), measure i_2 flowing OUT of Port 2
    # (opposite to i_in entering node n2 so that i_err = i_in - i_ret, negative feedback => K*R0 > 0)
    # Wait: let's verify sign explicitly with test voltage v_1!
    # Node n3 voltage with v_2 = 0: v_3 = v_1 * (R2 || RF) / (R1 + R2 || RF)
    # Current from n3 through RF into shorted n2 (flowing into n2, SAME dir as i_in):
    # i_into_n2 = v_3 / RF = v_1 * R2 / (R1*R2 + R1*RF + R2*RF)
    # Wait: when v_1 = v_out drops (< 0), current is PULLED out of n2, opposing i_in > 0!
    # Therefore current returning in subtraction convention (flowing OUT of n2 toward RF, i.e., i_ret = -i_into_n2):
    # K = i_ret / v_1 = -R2 / (R1*R2 + R1*RF + R2*RF) < 0!
    # Check: R0 < 0 (M1 CG non-inverting, M2 CS inverting), K < 0 => K * R0 > 0 (Negative feedback)!
    v1 = sp.Symbol("v_1")
    v3_k = v1 * par(R2, RF) / (R1 + par(R2, RF))
    i_from_n2_to_n3 = (0 - v3_k) / RF
    K = sp.simplify(i_from_n2_to_n3 / v1)
    K_expected = -R2 / (R1 * R2 + R1 * RF + R2 * RF)
    assert sp.simplify(K - K_expected) == 0, f"K mismatch: {K}"

    # 2. M1 CG exact small-signal check with r_O1 < inf (gamma = 0)
    # Apply test current i_s into M1 source (node s1), gate = 0, drain (node d1) has R_D1 to AC gnd
    vs1, vd1, is_test = sp.symbols("v_s1 v_d1 i_s")
    # KCL at d1: vd1/RD1 + gm1*(-vs1) + (vd1 - vs1)/rO1 = 0
    # KCL at s1: -is_test - gm1*(-vs1) + (vs1 - vd1)/rO1 = 0
    sol_cg = sp.solve(
        [
            sp.Eq(vd1 / RD1 - gm1 * vs1 + (vd1 - vs1) / rO1, 0),
            sp.Eq(-is_test + gm1 * vs1 + (vs1 - vd1) / rO1, 0),
        ],
        [vs1, vd1],
    )
    Rin_M1 = sp.simplify(sol_cg[vs1] / is_test)
    Rin_M1_expected = (rO1 + RD1) / (1 + gm1 * rO1)
    assert sp.simplify(Rin_M1 - Rin_M1_expected) == 0, f"Rin_M1 mismatch: {Rin_M1}"

    # Verify drain current transfer vd1 / is_test == RD1 identically even for finite r_O1!
    Z_d1 = sp.simplify(sol_cg[vd1] / is_test)
    assert sp.simplify(Z_d1 - RD1) == 0, f"vd1/is mismatch: {Z_d1}"
    print(f"CG M1 (r_O1 < inf): R_in,M1 = {Rin_M1}, v_d1/i_s1 = {Z_d1} (exact!)")

    # 3. Open-loop parameters
    Rin_OL = sp.simplify(par(Rin_M1, R_fb_in))
    Rout_OL = sp.simplify(par(rO2, R_fb_out))
    # Current divider at input: i_s1 / i_in = R_fb_in / (R_fb_in + Rin_M1)
    alpha_in = R_fb_in / (R_fb_in + Rin_M1)
    R0 = sp.simplify(alpha_in * RD1 * (-gm2 * Rout_OL))

    # 4. Closed-loop parameters (2-port)
    T = sp.simplify(K * R0)
    R_CL_2p = sp.simplify(R0 / (1 + T))
    Rin_CL_2p = sp.simplify(Rin_OL / (1 + T))
    Rout_CL_2p = sp.simplify(Rout_OL / (1 + T))

    # 5. Ideal large loop-gain limit (|K*R0| >> 1 => R_CL -> 1/K)
    R_CL_ideal = sp.simplify(1 / K)
    R_CL_ideal_expected = -(RF + R1 + R1 * RF / R2)
    assert sp.simplify(R_CL_ideal - R_CL_ideal_expected) == 0
    # Check single-resistor limit (R1 -> 0, R2 -> oo): R_CL_ideal -> -R_F
    single_rf_lim = sp.limit(sp.limit(R_CL_ideal, R1, 0), R2, sp.oo)
    assert single_rf_lim == -RF, f"Single RF limit mismatch: {single_rf_lim}"

    # 6. EXACT full-circuit KCL verification (numerical sanity check against 2-port approximation)
    # Circuit nodes: n2 (M1 source, i_in injected), n1 (M1 drain, M2 gate), vout (M2 drain), n3 (R1-R2-RF junction)
    vn2, vn1, vout, vn3, iin, itest = sp.symbols("v_n2 v_n1 v_out v_n3 i_in i_test")
    # KCL for R_CL and R_in,CL (inject i_in at n2, itest = 0):
    eq1 = sp.Eq(vn1 / RD1 - gm1 * vn2 + (vn1 - vn2) / rO1, 0)
    eq2 = sp.Eq(gm1 * vn2 + (vn2 - vn1) / rO1 + (vn2 - vn3) / RF - iin, 0)
    eq3 = sp.Eq((vn3 - vn2) / RF + vn3 / R2 + (vn3 - vout) / R1, 0)
    eq4 = sp.Eq(gm2 * vn1 + vout / rO2 + (vout - vn3) / R1 - itest, 0)

    sol_in = sp.solve([eq1, eq2, eq3, eq4.subs(itest, 0)], [vn2, vn1, vout, vn3])
    R_CL_exact = sp.simplify(sol_in[vout] / iin)
    Rin_CL_exact = sp.simplify(sol_in[vn2] / iin)

    sol_out = sp.solve([eq1, eq2.subs(iin, 0), eq3, eq4], [vn2, vn1, vout, vn3])
    Rout_CL_exact = sp.simplify(sol_out[vout] / itest)

    # Numerical comparison with realistic MOS TIA values
    vals = {
        gm1: 5e-3,
        gm2: 10e-3,
        rO1: 20e3,
        rO2: 15e3,
        RD1: 5e3,
        R1: 2e3,
        R2: 1e3,
        RF: 5e3,
    }
    rcl_2p_v = float(R_CL_2p.subs(vals))
    rcl_ex_v = float(R_CL_exact.subs(vals))
    rin_2p_v = float(Rin_CL_2p.subs(vals))
    rin_ex_v = float(Rin_CL_exact.subs(vals))
    rout_2p_v = float(Rout_CL_2p.subs(vals))
    rout_ex_v = float(Rout_CL_exact.subs(vals))
    T_v = float(T.subs(vals))
    K_v = float(K.subs(vals))

    err_rcl = abs((rcl_2p_v - rcl_ex_v) / rcl_ex_v) * 100
    err_rin = abs((rin_2p_v - rin_ex_v) / rin_ex_v) * 100
    err_rout = abs((rout_2p_v - rout_ex_v) / rout_ex_v) * 100

    print(f"K = {K}")
    print(f"R_fb,in = {R_fb_in}, R_fb,out = {R_fb_out}")
    print(f"Ideal |KR0|>>1 limit: 1/K = {R_CL_ideal_expected}")
    print(f"Single-RF limit (R1->0, R2->oo): {single_rf_lim}")
    print(f"Numerical check: T = {T_v:.2f}, 1/K = {1/K_v:.1f} Ohm")
    print(f"  R_CL:   2-port = {rcl_2p_v:.2f} Ohm, Exact = {rcl_ex_v:.2f} Ohm (diff = {err_rcl:.3f}%)")
    print(f"  R_in:   2-port = {rin_2p_v:.4f} Ohm, Exact = {rin_ex_v:.4f} Ohm (diff = {err_rin:.3f}%)")
    print(f"  R_out:  2-port = {rout_2p_v:.2f} Ohm, Exact = {rout_ex_v:.2f} Ohm (diff = {err_rout:.3f}%)")
    assert err_rcl < 1.0 and err_rin < 1.0 and err_rout < 1.0
    print("ALL Q2 CHECKS PASSED.")


if __name__ == "__main__":
    main()
