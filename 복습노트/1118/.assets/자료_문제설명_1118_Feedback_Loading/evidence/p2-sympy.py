import sympy as sp

def solve_p2():
    gm1, gm2, RD1, RD2, RF = sp.symbols('g_m1 g_m2 R_D1 R_D2 R_F', positive=True)
    iin, vin, vx, vout = sp.symbols('i_in v_in v_X v_out')

    # 1) Exact small-signal KCL (lambda = 0)
    # Input node: i_in + (v_out - v_in)/R_F - g_m1*v_in = 0
    # Node X: -g_m1*v_in + v_X/R_D1 = 0
    # Output node: g_m2*v_X + v_out/R_D2 + (v_out - v_in)/R_F = 0
    eq1 = sp.Eq(iin + (vout - vin)/RF - gm1*vin, 0)
    eq2 = sp.Eq(-gm1*vin + vx/RD1, 0)
    eq3 = sp.Eq(gm2*vx + vout/RD2 + (vout - vin)/RF, 0)

    sol = sp.solve([eq1, eq2, eq3], [vin, vx, vout])
    Av_exact = sp.factor(sp.simplify(sol[vout] / iin))
    vx_over_iin = sp.factor(sp.simplify(sol[vx] / iin))
    vin_over_iin = sp.factor(sp.simplify(sol[vin] / iin))

    # 2) Shunt-Shunt Feedback with Loading (Y-parameter decomposition, unilateral forward Y21=0)
    # Input loading: R_F in parallel with 1/g_m1
    # Output loading: R_F in parallel with R_D2
    Rin_loaded = (1/gm1) * RF / (1/gm1 + RF)
    Rout_loaded = RD2 * RF / (RD2 + RF)
    R0_loaded = sp.factor(-gm1 * Rin_loaded * RD1 * gm2 * Rout_loaded)
    K = -1 / RF
    KR0_loaded = sp.factor(K * R0_loaded)
    Acl_loaded = sp.factor(sp.simplify(R0_loaded / (1 + KR0_loaded)))

    # 3) Large R_F approximation (R_F >> 1/g_m1, R_D2, and g_m1*g_m2*R_D1 >> 1/R_F)
    R0_approx = -gm2 * RD1 * RD2
    KR0_approx = sp.simplify(K * R0_approx)
    Acl_approx = sp.simplify(R0_approx / (1 + KR0_approx))

    # Asymptotic check: scale RF -> S*RF_0, keep KR0 finite? Or keep g_m2*R_D1*R_D2/R_F = T finite!
    # Let T = g_m2*R_D1*R_D2/R_F => R_F = g_m2*R_D1*R_D2 / T, then let g_m2*R_D1 -> oo?
    # Better: let eps = 1/R_F, hold T = g_m2*R_D1*R_D2/R_F fixed? No, express R_D1 = T*R_F/(g_m2*R_D2),
    # or equivalently check ratio Av_exact / Acl_approx as R_F -> oo while keeping T = K*R0_approx symbolic.
    T = sp.symbols('T', positive=True)
    # Substitute gm2*RD1*RD2 = T*RF => RD1 = T*RF/(gm2*RD2)
    ratio_exact_to_approx = sp.simplify((Av_exact / Acl_approx).subs(RD1, T*RF/(gm2*RD2)))
    limit_ratio = sp.simplify(sp.limit(ratio_exact_to_approx, RF, sp.oo))

    # Polarity / Sign check for (a) negative feedback
    # Check signs of sensitivities when RF > 0, gm > 0, R > 0:
    # Open-loop forward path: d(vin)/d(iin) > 0, d(vX)/d(vin) > 0, d(vout)/d(vX) < 0 => R0 < 0
    # Feedback current into input node: i_RF = (v_out - v_in)/R_F. With v_in=0, i_RF = v_out/R_F = -K*v_out?
    # Wait: i_err = i_in - K*v_out = i_in + v_out/R_F = i_in + i_RF.
    # Since R0 < 0 and K = -1/R_F < 0, loop gain T_loop = K * R0 > 0 => 1 + K*R0 > 1 => Negative feedback.

    # Numerical sanity check: gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm
    # Note: 1/gm1 = 500 Ohm << 50 kOhm, RD2 = 5 kOhm << 50 kOhm, KR0 = 2e-3*5e3*5e3/50e3 = 1.0
    num = {gm1: 2e-3, gm2: 2e-3, RD1: 5e3, RD2: 5e3, RF: 50e3}
    Av_ex_num = float(Av_exact.subs(num))
    Av_ld_num = float(Acl_loaded.subs(num))
    Av_ap_num = float(Acl_approx.subs(num))
    R0_ap_num = float(R0_approx.subs(num))
    KR0_ap_num = float(KR0_approx.subs(num))

    print("P2 (E12.18) Independent SymPy Verification")
    print("=" * 60)
    print("(a) Negative Feedback Proof:")
    print(f"    Forward open-loop transimpedance R0 (approx, large R_F) = {R0_approx} < 0")
    print(f"    Forward open-loop transimpedance R0 (loaded)            = {R0_loaded} < 0")
    print(f"    Feedback factor K (i_F = K*v_out = -i_RF)               = {K} < 0")
    print(f"    Loop gain K*R0 (approx) = {KR0_approx} > 0")
    print(f"    Loop gain K*R0 (loaded) = {KR0_loaded} > 0")
    print("    Signal trace: i_in(+) -> v_in(+) -> V_GS1(-) -> I_D1(-) -> v_X(+) -> I_D2(+) -> v_out(-)")
    print("    => i_RF = (v_out - v_in)/R_F decreases (current shunted away from M1 source), opposing i_in(+).")
    print("\n(b) Open-loop Gain (Transimpedance R0):")
    print(f"    R0 (large R_F) = {R0_approx}")
    print(f"    R0 (exact loading) = {R0_loaded}")
    print("\n(c) Closed-loop Gain (V_out / I_in):")
    print(f"    Acl (approx, Eq. 12.72) = {Acl_approx}")
    print(f"    Acl (loaded, Y21=0)     = {Acl_loaded}")
    print(f"    Av_exact (full KCL)     = {Av_exact}")
    print(f"    Limit of (Av_exact / Acl_approx) as R_F -> oo (with K*R0 = T fixed) = {limit_ratio}")
    print("\nNumerical Sanity Check (gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm):")
    print(f"    R0 (approx)   = {R0_ap_num:.2f} Ohm")
    print(f"    K*R0 (approx) = {KR0_ap_num:.4f} (> 0)")
    print(f"    Acl_approx    = {Av_ap_num:.2f} Ohm")
    print(f"    Acl_loaded    = {Av_ld_num:.2f} Ohm")
    print(f"    Av_exact      = {Av_ex_num:.2f} Ohm")

    assert limit_ratio == 1
    assert KR0_ap_num > 0

if __name__ == "__main__":
    solve_p2()
