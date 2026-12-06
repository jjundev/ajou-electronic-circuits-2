import sympy as sp

def main():
    gm1, gm2, RD, RM, RF, ro2 = sp.symbols('g_m1 g_m2 R_D R_M R_F r_O2', positive=True)
    Iin, It = sp.symbols('I_in I_t')
    VS, VX, Vout = sp.symbols('V_S V_X V_out')

    print("=== P4 (E12.33, Fig 12.62(a)): V-C 귀환 증폭기 및 E12.32(C-C)와의 비교 ===")

    # 1. Direct Small-Signal KCL (Exact, r_O1 = oo)
    # S1: Iin = gm1*VS + (VS - Vout)/RF
    # X:  VX = gm1*RD*VS
    # Vout: -gm2*VX = Vout/ro2 + Vout/RM + (Vout - VS)/RF
    eq_S1 = sp.Eq(Iin - gm1 * VS - (VS - Vout) / RF, 0)
    eq_X = sp.Eq(VX / RD - gm1 * VS, 0)
    eq_Vout = sp.Eq(-gm2 * VX - Vout / ro2 - Vout / RM - (Vout - VS) / RF, 0)

    sol = sp.solve([eq_S1, eq_X, eq_Vout], (VS, VX, Vout), dict=True)[0]
    RO_closed_exact = sp.factor(sp.simplify(sol[Vout] / Iin))
    Rin_closed_exact = sp.factor(sp.simplify(sol[VS] / Iin))

    # Exact closed-loop output impedance at Vout node (Iin = 0, inject It into Vout)
    VS_t, VX_t, Vout_t = sp.symbols('V_S_t V_X_t V_out_t')
    eq_t_S1 = sp.Eq(0 - gm1 * VS_t - (VS_t - Vout_t) / RF, 0)
    eq_t_X = sp.Eq(VX_t / RD - gm1 * VS_t, 0)
    eq_t_Vout = sp.Eq(It - gm2 * VX_t - Vout_t / ro2 - Vout_t / RM - (Vout_t - VS_t) / RF, 0)
    sol_t = sp.solve([eq_t_S1, eq_t_X, eq_t_Vout], (VS_t, VX_t, Vout_t), dict=True)[0]
    Rout_closed_exact = sp.factor(sp.simplify(sol_t[Vout_t] / It))

    print("\n[1] Direct Small-Signal (Exact)")
    print("R_O_closed_exact = V_out / I_in =", RO_closed_exact)
    print("R_in_closed_exact = V_S / I_in =", Rin_closed_exact)
    print("R_out_closed_exact (at V_out node) =", Rout_closed_exact)

    # 2. Razavi 2-Port V-C Feedback Method (Fig 12.53(b), 12.54(b))
    # 반송 복제(입력 S1): 포트1(Vout) 단락 => RF
    Rin_open = sp.simplify(1 / (gm1 + 1 / RF))
    # 감지 복제(출력 Vout): 포트2(S1) 단락 => RF || RM
    Rout_open = sp.simplify(1 / (1 / ro2 + 1 / RM + 1 / RF))
    # Open-loop transresistance gain R_O,open = V_out / I_in |_open
    RO_open = sp.simplify(-gm1 * gm2 * RD * Rin_open * Rout_open)
    # Feedback factor K = I_F / V_1 (포트1 Vout에 V1 인가, 포트2 S1 단락 시 S1->Vout 방향 I_F = -V1/RF)
    K = -1 / RF
    L_loop = sp.simplify(K * RO_open)  # > 0

    RO_closed_fb = sp.factor(sp.simplify(RO_open / (1 + L_loop)))
    Rin_closed_fb = sp.factor(sp.simplify(Rin_open / (1 + L_loop)))
    Rout_closed_fb = sp.factor(sp.simplify(Rout_open / (1 + L_loop)))

    print("\n[2] Razavi 2-Port V-C Feedback Method")
    print("R_in_open = (1/g_m1) || R_F =", Rin_open)
    print("R_out_open = r_O2 || R_M || R_F =", Rout_open)
    print("R_O_open =", RO_open)
    print("K = -1 / R_F =", K)
    print("Loop gain L = K * R_O_open =", L_loop)
    print("R_O_closed (2-port) =", RO_closed_fb)
    print("R_in_closed (2-port) =", Rin_closed_fb)
    print("R_out_closed (2-port) =", Rout_closed_fb)

    # 3. Feedthrough 비교 (Exact vs 2-port)
    num_ex, den_ex = sp.fraction(sp.together(RO_closed_exact))
    num_fb, den_fb = sp.fraction(sp.together(RO_closed_fb))
    num_fb_norm = sp.simplify(num_fb / RF)
    den_fb_norm = sp.simplify(den_fb / RF)
    print("\n[3] Feedthrough Comparison (Exact vs 2-port)")
    print("Exact R_O numerator            =", sp.factor(num_ex))
    print("2-port R_O numerator / R_F     =", sp.factor(num_fb_norm))
    print("Numerator diff (Exact - 2-port/R_F)   =", sp.simplify(num_ex - num_fb_norm))
    print("Denominator diff (Exact - 2-port/R_F) =", sp.simplify(den_ex - den_fb_norm))
    # 피드스루 1/RF 가 gm1*gm2*RD 에 비해 0일 때 및 gm1*RF >> 1 일 때 일치 확인
    assert sp.simplify(sp.limit(RO_closed_exact, RF, sp.oo) - sp.limit(RO_closed_fb, RF, sp.oo)) == 0
    assert sp.simplify(sp.limit(Rout_closed_exact, RF, sp.oo) - sp.limit(Rout_closed_fb, RF, sp.oo)) == 0

    # 4. E12.32 (C-C, Fig 12.61(a)) vs E12.33 (V-C, Fig 12.62(a)) 비교 검증
    # (a) R_L = 0 이면 두 회로의 물리적 회로는 동일 -> Exact R_in_closed 항등 일치!
    # E12.32 Exact (with RL=0):
    VS_c, VX_c, VD2_c, VP_c, Iout_c = sp.symbols('V_S_c V_X_c V_D2_c V_P_c I_out_c')
    sol_cc = sp.solve([
        sp.Eq(Iin - gm1 * VS_c - (VS_c - VP_c) / RF, 0),
        sp.Eq(VX_c / RD - gm1 * VS_c, 0),
        sp.Eq(Iout_c + gm2 * VX_c + VD2_c / ro2, 0),
        sp.Eq(VD2_c - VP_c, 0),  # R_L = 0
        sp.Eq(Iout_c + (VS_c - VP_c) / RF - VP_c / RM, 0)
    ], (VS_c, VX_c, VD2_c, VP_c, Iout_c), dict=True)[0]
    Rin_cc_exact_RL0 = sp.simplify(sol_cc[VS_c] / Iin)
    diff_Rin_phys = sp.simplify(Rin_closed_exact - Rin_cc_exact_RL0)
    assert diff_Rin_phys == 0, f"Physical circuit Rin mismatch: {diff_Rin_phys}"

    # (b) 강귀환 극한 (gm1*gm2*RD -> oo) 에서 2-port 근사식들의 수렴 비교
    # R_O,closed -> 1/K = -R_F
    G_sym = sp.Symbol('G_fwd', positive=True)
    RO_ideal_limit = sp.limit(RO_closed_fb.subs(gm2, G_sym / (gm1 * RD)), G_sym, sp.oo)
    assert sp.simplify(RO_ideal_limit - (-RF)) == 0

    # E12.32 (C-C, RL=0) 2-port R_in_closed 와 E12.33 (V-C) 2-port R_in_closed 의 강귀환 극한 비교
    Rin_open_cc = 1 / (gm1 + 1 / (RF + RM))
    RF_par_RM = RF * RM / (RF + RM)
    AI_open_cc_RL0 = -gm1 * gm2 * RD * Rin_open_cc * ro2 / (ro2 + RF_par_RM)
    L_cc_RL0 = (-RM / (RM + RF)) * AI_open_cc_RL0
    Rin_closed_cc_2p = Rin_open_cc / (1 + L_cc_RL0)

    ratio_Rin_strong_fb = sp.simplify(
        sp.limit((Rin_closed_fb / Rin_closed_cc_2p).subs(gm2, G_sym / (gm1 * RD)), G_sym, sp.oo)
    )
    assert ratio_Rin_strong_fb == 1, f"Strong feedback Rin ratio mismatch: {ratio_Rin_strong_fb}"

    print("\n[4] Comparison with E12.32 (C-C, Fig 12.61(a))")
    print("Physical check (R_L=0): Exact R_in_closed(V-C) - Exact R_in_closed(C-C, RL=0) =", diff_Rin_phys)
    print("Ideal closed-loop transresistance limit (g_m2 -> oo): R_O_closed ->", RO_ideal_limit, "(= 1/K)")
    print("Strong-feedback 2-port R_in_closed ratio (V-C / C-C at R_L=0, g_m2 -> oo) =", ratio_Rin_strong_fb)

    # 5. 수치 검증
    vals = {gm1: 2e-3, gm2: 5e-3, RD: 5e3, ro2: 20e3, RF: 10e3, RM: 200.0}
    print("\n[5] Numerical Verification (gm1=2mS, gm2=5mS, RD=5k, ro2=20k, RF=10k, RM=200)")
    print("R_in_open =", float(Rin_open.subs(vals)), "Ohm")
    print("R_out_open =", float(Rout_open.subs(vals)), "Ohm")
    print("R_O_open =", float(RO_open.subs(vals)), "Ohm")
    print("K =", float(K.subs(vals)), "S")
    print("L = K * R_O_open =", float(L_loop.subs(vals)))
    print("R_O_closed (Exact) =", float(RO_closed_exact.subs(vals)), "Ohm",
          "vs (2-port) =", float(RO_closed_fb.subs(vals)), "Ohm")
    print("R_in_closed (Exact) =", float(Rin_closed_exact.subs(vals)), "Ohm",
          "vs (2-port) =", float(Rin_closed_fb.subs(vals)), "Ohm")
    print("R_out_closed (Exact) =", float(Rout_closed_exact.subs(vals)), "Ohm",
          "vs (2-port) =", float(Rout_closed_fb.subs(vals)), "Ohm")

    # KCL 잔차 확인
    s = {k: float(v.subs(vals).subs(Iin, 1e-3)) for k, v in sol.items()}
    res1 = abs(1e-3 - vals[gm1]*s[VS] - (s[VS]-s[Vout])/vals[RF])
    res2 = abs(s[VX]/vals[RD] - vals[gm1]*s[VS])
    res3 = abs(-vals[gm2]*s[VX] - s[Vout]/vals[ro2] - s[Vout]/vals[RM] - (s[Vout]-s[VS])/vals[RF])
    max_res = max(res1, res2, res3)
    print(f"Max KCL/KVL numerical residual = {max_res:.3e}")
    assert max_res < 1e-12

if __name__ == "__main__":
    main()
