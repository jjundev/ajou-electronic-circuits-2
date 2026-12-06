import sympy as sp

def main():
    # 기호 정의 (양의 실수 파라미터)
    gm1, gm2, RD, RL, RM = sp.symbols('g_m1 g_m2 R_D R_L R_M', positive=True)
    Vin, It = sp.symbols('V_in I_t')
    VF, VX, VS2, Iout = sp.symbols('V_F V_X V_S2 I_out')

    print("=== P1 (2021-1 기말 Q4): CG(M1) + Source Follower(M2) C-V 귀환 (lambda = 0) ===")

    # 1. 직접 소신호 KCL/KVL 해석 (Exact)
    # 노드: S1 = Vin, G1 = VF, D1 = X, G2 = X, D2 = VDD(AC GND), S2 -> Laser(RL) -> VF -> RM -> GND
    eq_X = sp.Eq(VX / RD + gm1 * (VF - Vin), 0)
    eq_S2 = sp.Eq(Iout - gm2 * (VX - VS2), 0)
    eq_laser = sp.Eq(VS2 - VF - Iout * RL, 0)
    eq_VF = sp.Eq(VF - Iout * RM, 0)

    sol = sp.solve([eq_X, eq_S2, eq_laser, eq_VF], (VX, VS2, VF, Iout), dict=True)[0]
    Iout_exact = sp.simplify(sol[Iout])
    VF_exact = sp.simplify(sol[VF])

    A_closed_exact = sp.simplify(Iout_exact / Vin)
    # 입력 전류 Iin: Vin(M1 소스)으로 들어가는 전류 = -ID1 = gm1*(Vin - VF)
    Iin_exact = sp.simplify(gm1 * (Vin - VF_exact))
    Zin_closed_exact = sp.simplify(Vin / Iin_exact)

    print("\n[1] Direct Small-Signal (Exact)")
    print("A_closed_exact = I_out / V_in =", sp.factor(A_closed_exact))
    print("Z_in_closed_exact = V_in / I_in =", sp.apart(Zin_closed_exact, gm1))

    # 2. Razavi C-V 귀환 해석
    # C-V 귀환: 출력 전류 I_out을 감지(R_M 양단 전압 V_F = R_M * I_out)하여 입력에 직렬 전압으로 반송
    # M1 게이트 전류 = 0이므로 반송 복제의 입력 로딩 없음, 출력 루프에서는 R_M이 R_L과 직렬로 유지됨.
    A_open = sp.simplify(gm1 * RD * gm2 / (1 + gm2 * (RL + RM)))
    K = RM
    L_loop = sp.simplify(K * A_open) # 루프 이득 (크기, return ratio T = L_loop; 부호 포함 시 -L_loop)

    A_closed_fb = sp.simplify(A_open / (1 + L_loop))
    Zin_open = 1 / gm1
    Zin_closed_fb = sp.simplify(Zin_open * (1 + L_loop))

    diff_A = sp.simplify(A_closed_exact - A_closed_fb)
    diff_Zin = sp.simplify(Zin_closed_exact - Zin_closed_fb)
    assert diff_A == 0, f"A_closed mismatch: {diff_A}"
    assert diff_Zin == 0, f"Zin_closed mismatch: {diff_Zin}"

    print("\n[2] Razavi C-V Feedback Method")
    print("A_open =", A_open)
    print("K = V_F / I_out =", K)
    print("Loop gain T = K * A_open =", L_loop, " (return ratio with negative sign = -T)")
    print("A_closed_fb =", sp.factor(A_closed_fb))
    print("Z_in_open =", Zin_open)
    print("Z_in_closed_fb =", Zin_closed_fb)
    print("Symbolic check (A_closed_exact - A_closed_fb) =", diff_A)
    print("Symbolic check (Z_in_closed_exact - Z_in_closed_fb) =", diff_Zin)

    # 3. Closed-loop Output Impedance (포트 정의별 정확한 계산 및 비교)
    # 정의 A (레이저 R_L을 부하로 보고 R_L을 떼어낸 두 단자 S2 - VF 사이에서 본 출력 임피던스)
    # Vin = 0, S2로 테스트 전류 It 유입, VF에서 It 유출 (Vt = VS2 - VF)
    VF_t, VX_t, VS2_t = sp.symbols('V_F_t V_X_t V_S2_t')
    eq_t_VF = sp.Eq(VF_t / RM + It, 0)
    eq_t_X = sp.Eq(VX_t / RD + gm1 * (VF_t - 0), 0)
    eq_t_S2 = sp.Eq(It + gm2 * (VX_t - VS2_t), 0)
    sol_t = sp.solve([eq_t_VF, eq_t_X, eq_t_S2], (VF_t, VX_t, VS2_t), dict=True)[0]
    Zout_closed_exact_port = sp.simplify((sol_t[VS2_t] - sol_t[VF_t]) / It)

    # Blackman's theorem 검증: Zout_0 * (1 + T_sc)/(1 + T_oc)
    # R_L 제거 포트(S2-VF)가 open이면 I_out=0 => T_oc = 0; short이면 R_L=0 => T_sc = L_loop(R_L=0)
    Zout_open_port = 1 / gm2 + RM
    T_sc = L_loop.subs(RL, 0)
    T_oc = 0
    Zout_closed_blackman = sp.simplify(Zout_open_port * (1 + T_sc) / (1 + T_oc))
    # 총 루프 임피던스 (Zout_open + R_L)*(1 + L_loop) - R_L 검증
    Zout_closed_via_total = sp.simplify((Zout_open_port + RL) * (1 + L_loop) - RL)

    assert sp.simplify(Zout_closed_exact_port - Zout_closed_blackman) == 0
    assert sp.simplify(Zout_closed_exact_port - Zout_closed_via_total) == 0

    # 참고: Razavi 약식 표기 Zout_open * (1 + K*A_open) (R_L 포함 A_open 그대로 곱함)
    Zout_closed_razavi_approx = sp.simplify(Zout_open_port * (1 + L_loop))

    # 참고: 만약 S2 노드와 접지(GND) 사이를 본다면 (R_L + R_M이 S2-GND 경로에 병렬로 존재할 때)
    # 테스트 전류 It를 S2에 주입하고 GND를 기준으로 본 임피던스 (Vin = 0)
    VF_g, VX_g, VS2_g = sp.symbols('V_F_g V_X_g V_S2_g')
    I_load_g = (VS2_g - VF_g) / RL
    eq_g_VF = sp.Eq(VF_g / RM - I_load_g, 0)
    eq_g_X = sp.Eq(VX_g / RD + gm1 * VF_g, 0)
    eq_g_S2 = sp.Eq(It + gm2 * (VX_g - VS2_g) - I_load_g, 0)
    sol_g = sp.solve([eq_g_VF, eq_g_X, eq_g_S2], (VF_g, VX_g, VS2_g), dict=True)[0]
    Zout_S2_to_GND = sp.simplify(sol_g[VS2_g] / It)
    # 이는 정확히 Zout_closed_exact_port와... 아니, S2-GND는 M2 출력과 (RL+RM)이 병렬? 확인!
    # 확인: I_load_g = VS2_g / (RL + RM), VF_g = RM/(RL+RM)*VS2_g => VX_g = -gm1*RD*RM/(RL+RM)*VS2_g
    # It = VS2_g/(RL+RM) + gm2*(VS2_g - VX_g) = VS2_g * [1/(RL+RM) + gm2*(1 + gm1*RD*RM/(RL+RM))]
    # => Z_S2_GND = (RL + RM) || (1/gm2) / ... = (1/gm2) / [1 + L_loop] ? Wait: let's print it!

    print("\n[3] Output Impedance Analysis")
    print("Z_out_open (across Laser terminals S2-VF, R_L removed) =", Zout_open_port)
    print("Z_out_closed (Exact / Blackman across Laser terminals S2-VF) =", Zout_closed_exact_port)
    print("  = (1/g_m2 + R_M) * (1 + T_sc), where T_sc = T(R_L=0) =", T_sc)
    print("  Check (Z_out_closed_exact - Blackman) =", sp.simplify(Zout_closed_exact_port - Zout_closed_blackman))
    print("  Check ((Z_out_open + R_L)*(1 + L_loop) - R_L - Exact) =", sp.simplify(Zout_closed_via_total - Zout_closed_exact_port))
    print("Z_out_closed (Textbook formula Z_out_open*(1 + K*A_open) with R_L inside A_open) =", Zout_closed_razavi_approx)
    print("  (Note: coincides with Exact when R_L -> 0, or if R_L is included then subtracted)")
    print("Z_S2_to_GND (reference: S2 node to GND with R_L+R_M attached) =", Zout_S2_to_GND)

    # 4. 수치 검증
    vals = {gm1: 2e-3, gm2: 4e-3, RD: 5e3, RL: 50.0, RM: 200.0}
    print("\n[4] Numerical Verification (gm1=2mS, gm2=4mS, RD=5k, RL=50, RM=200)")
    print("A_open =", float(A_open.subs(vals)), "A/V")
    print("K =", float(K.subs(vals)), "Ohm")
    print("L = K*A_open =", float(L_loop.subs(vals)))
    print("A_closed =", float(A_closed_exact.subs(vals)), "A/V")
    print("Z_in_open =", float(Zin_open.subs(vals)), "Ohm")
    print("Z_in_closed =", float(Zin_closed_exact.subs(vals)), "Ohm")
    print("Z_out_open (Laser port) =", float(Zout_open_port.subs(vals)), "Ohm")
    print("Z_out_closed (Exact Laser port) =", float(Zout_closed_exact_port.subs(vals)), "Ohm")
    print("Z_out_closed (Textbook formula w/ R_L in A_open) =", float(Zout_closed_razavi_approx.subs(vals)), "Ohm")

    # KCL 수치 잔차 확인
    num_Iout = float(Iout_exact.subs(vals).subs(Vin, 1.0))
    num_VF = float(VF_exact.subs(vals).subs(Vin, 1.0))
    num_VX = float(sol[VX].subs(vals).subs(Vin, 1.0))
    num_VS2 = float(sol[VS2].subs(vals).subs(Vin, 1.0))
    res1 = abs(num_VX / vals[RD] + vals[gm1] * (num_VF - 1.0))
    res2 = abs(num_Iout - vals[gm2] * (num_VX - num_VS2))
    res3 = abs(num_VS2 - num_VF - num_Iout * vals[RL])
    res4 = abs(num_VF - num_Iout * vals[RM])
    max_res = max(res1, res2, res3, res4)
    print(f"Max KCL/KVL numerical residual = {max_res:.3e}")
    assert max_res < 1e-12

if __name__ == "__main__":
    main()
