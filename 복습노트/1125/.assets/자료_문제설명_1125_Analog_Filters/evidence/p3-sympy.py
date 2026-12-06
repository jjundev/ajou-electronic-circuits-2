import sympy as sp

def main():
    gm1, gm2, RD, RL, RM, RF, ro2 = sp.symbols('g_m1 g_m2 R_D R_L R_M R_F r_O2', positive=True)
    Iin, It = sp.symbols('I_in I_t')
    VS, VX, VD2, VP, Iout = sp.symbols('V_S V_X V_D2 V_P I_out')

    print("=== P3 (E12.32, Fig 12.61(a)): C-C 귀환 레이저 드라이버 (r_O2 < oo) ===")

    # 1. Direct Small-Signal KCL (Exact, r_O1 = oo)
    # S1 (입력 노드): Iin 유입, M1 소스로 gm1*VS 유출, RF 통해 P로 (VS-VP)/RF 유출
    # X: VX/RD + gm1*(-VS) = 0 => VX = gm1*RD*VS
    # M2 (PMOS CS, S=VDD=AC GND, G=X, D=D2): Iout = I_SD2 = -gm2*VX - VD2/ro2
    # Laser(RL): Iout = (VD2 - VP)/RL
    # P: Iout + (VS - VP)/RF = VP/RM
    eq_S1 = sp.Eq(Iin - gm1 * VS - (VS - VP) / RF, 0)
    eq_X = sp.Eq(VX / RD - gm1 * VS, 0)
    eq_M2 = sp.Eq(Iout + gm2 * VX + VD2 / ro2, 0)
    eq_RL = sp.Eq(Iout - (VD2 - VP) / RL, 0)
    eq_P = sp.Eq(Iout + (VS - VP) / RF - VP / RM, 0)

    sol = sp.solve([eq_S1, eq_X, eq_M2, eq_RL, eq_P], (VS, VX, VD2, VP, Iout), dict=True)[0]
    AI_closed_exact = sp.factor(sp.simplify(sol[Iout] / Iin))
    Rin_closed_exact = sp.factor(sp.simplify(sol[VS] / Iin))

    # Exact closed-loop output impedance across Laser terminals (D2 - P, R_L removed)
    # Iin = 0, test current It enters D2 and leaves P (Vt = VD2 - VP)
    VS_t, VX_t, VD2_t, VP_t = sp.symbols('V_S_t V_X_t V_D2_t V_P_t')
    eq_t_S1 = sp.Eq(0 - gm1 * VS_t - (VS_t - VP_t) / RF, 0)
    eq_t_X = sp.Eq(VX_t / RD - gm1 * VS_t, 0)
    eq_t_M2 = sp.Eq(-It + gm2 * VX_t + VD2_t / ro2, 0)  # I_SD2 = -It
    eq_t_P = sp.Eq(-It + (VS_t - VP_t) / RF - VP_t / RM, 0)
    sol_t = sp.solve([eq_t_S1, eq_t_X, eq_t_M2, eq_t_P], (VS_t, VX_t, VD2_t, VP_t), dict=True)[0]
    Rout_closed_exact = sp.factor(sp.simplify((sol_t[VD2_t] - sol_t[VP_t]) / It))

    print("\n[1] Direct Small-Signal (Exact)")
    print("A_I_closed_exact =", AI_closed_exact)
    print("R_in_closed_exact =", Rin_closed_exact)
    print("R_out_closed_exact (Laser terminals D2-P) =", Rout_closed_exact)

    # 2. Razavi 2-Port C-C Feedback Method (Fig 12.53(c), 12.54(c))
    # 반송 복제(입력 S1): 포트1(P) 개방 => RF + RM
    Rin_open = sp.simplify(1 / (gm1 + 1 / (RF + RM)))
    # 감지 복제(출력 P): 포트2(S1) 단락 => RF || RM
    RF_par_RM = RF * RM / (RF + RM)
    Rout_open = sp.simplify(ro2 + RF_par_RM)
    # Open-loop current gain (부하 RL 포함)
    AI_open = sp.simplify(-gm1 * gm2 * RD * Rin_open * ro2 / (ro2 + RL + RF_par_RM))
    # Feedback factor K = I_F / I_1 (포트1 P에 I1 유입, 포트2 S1 단락 시 S1->P 방향 I_F)
    K = -RM / (RM + RF)
    L_loop = sp.simplify(K * AI_open)  # > 0

    AI_closed_fb = sp.factor(sp.simplify(AI_open / (1 + L_loop)))
    Rin_closed_fb = sp.factor(sp.simplify(Rin_open / (1 + L_loop)))
    Rout_closed_razavi = sp.factor(sp.simplify(Rout_open * (1 + L_loop)))
    Rout_closed_blackman_2port = sp.factor(sp.simplify(Rout_open * (1 + L_loop.subs(RL, 0))))

    print("\n[2] Razavi 2-Port C-C Feedback Method")
    print("R_in_open =", Rin_open)
    print("R_out_open =", Rout_open)
    print("A_I_open =", AI_open)
    print("K =", K)
    print("Loop gain L = K * A_I_open =", L_loop)
    print("A_I_closed (2-port) =", AI_closed_fb)
    print("R_in_closed (2-port) =", Rin_closed_fb)
    print("R_out_closed (Razavi textbook: R_out_open*(1 - RM/(RM+RF)*A_I_open)) =", Rout_closed_razavi)
    print("R_out_closed (2-port w/ R_L=0 loop gain) =", Rout_closed_blackman_2port)

    # 3. Exact vs Razavi 2-port 구조적 차이 검증 (feedthrough 항 추출)
    # 2-port 분자·분모에서 (RF+RM) 약분(1개) 후 Exact 분자·분모와 비교
    num_ex, den_ex = sp.fraction(sp.together(AI_closed_exact))
    num_fb, den_fb = sp.fraction(sp.together(AI_closed_fb))
    num_fb_norm = sp.simplify(num_fb / (RF + RM))
    den_fb_norm = sp.simplify(den_fb / (RF + RM))
    print("\n[3] Feedthrough & Approximation Comparison")
    print("Exact A_I numerator             =", sp.factor(num_ex))
    print("2-port A_I numerator / (RF+RM)  =", sp.factor(num_fb_norm))
    print("Numerator diff (Exact - 2-port) =", sp.simplify(num_ex - num_fb_norm))
    print("Denominator diff (Exact - 2-port/(RF+RM)) =", sp.simplify(den_ex - den_fb_norm))

    # 극한 확인: RF -> oo (개루프/피드스루 소멸)
    assert sp.simplify(sp.limit(AI_closed_exact, RF, sp.oo) - sp.limit(AI_closed_fb, RF, sp.oo)) == 0
    assert sp.simplify(sp.limit(Rin_closed_exact, RF, sp.oo) - sp.limit(Rin_closed_fb, RF, sp.oo)) == 0
    assert sp.simplify(sp.limit(Rout_closed_exact, RF, sp.oo) - sp.limit(Rout_closed_razavi, RF, sp.oo)) == 0
    print("Limit R_F -> oo check: Exact and 2-port match identically!")

    # Rout_closed_exact vs Rout_closed_blackman_2port 차이: 기저 저항만 RM||(RF+1/gm1) vs RM||RF (gm1->oo 시 동일)
    diff_Rout_base = sp.simplify(Rout_closed_exact - Rout_closed_blackman_2port)
    print("R_out_closed_exact - R_out_closed_2port(R_L=0) =", diff_Rout_base)
    print("Limit g_m1 -> oo of that difference (normalized by 1) =", sp.limit(diff_Rout_base, gm1, sp.oo))
    assert sp.limit(diff_Rout_base, gm1, sp.oo) == 0

    # 4. 수치 검증
    vals = {
        gm1: 2e-3, gm2: 5e-3, RD: 5e3,
        ro2: 20e3, RF: 10e3, RM: 200.0, RL: 50.0
    }
    print("\n[4] Numerical Verification (gm1=2mS, gm2=5mS, RD=5k, ro2=20k, RF=10k, RM=200, RL=50)")
    print("R_in_open =", float(Rin_open.subs(vals)), "Ohm")
    print("R_out_open =", float(Rout_open.subs(vals)), "Ohm")
    print("A_I_open =", float(AI_open.subs(vals)), "A/A")
    print("K =", float(K.subs(vals)))
    print("L = K * A_I_open =", float(L_loop.subs(vals)))
    print("A_I_closed (Exact) =", float(AI_closed_exact.subs(vals)),
          "vs (2-port) =", float(AI_closed_fb.subs(vals)))
    print("R_in_closed (Exact) =", float(Rin_closed_exact.subs(vals)), "Ohm",
          "vs (2-port) =", float(Rin_closed_fb.subs(vals)), "Ohm")
    print("R_out_closed (Exact) =", float(Rout_closed_exact.subs(vals)), "Ohm")
    print("R_out_closed (Razavi textbook) =", float(Rout_closed_razavi.subs(vals)), "Ohm")
    print("R_out_closed (2-port, R_L=0) =", float(Rout_closed_blackman_2port.subs(vals)), "Ohm")

    # KCL 잔차 확인
    s = {k: float(v.subs(vals).subs(Iin, 1e-3)) for k, v in sol.items()}
    res1 = abs(1e-3 - vals[gm1]*s[VS] - (s[VS]-s[VP])/vals[RF])
    res2 = abs(s[VX]/vals[RD] - vals[gm1]*s[VS])
    res3 = abs(s[Iout] + vals[gm2]*s[VX] + s[VD2]/vals[ro2])
    res4 = abs(s[Iout] - (s[VD2]-s[VP])/vals[RL])
    res5 = abs(s[Iout] + (s[VS]-s[VP])/vals[RF] - s[VP]/vals[RM])
    max_res = max(res1, res2, res3, res4, res5)
    print(f"Max KCL/KVL numerical residual = {max_res:.3e}")
    assert max_res < 1e-12

if __name__ == "__main__":
    main()
