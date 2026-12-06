import sympy as sp

def main():
    # 기호 정의 (양의 실수)
    gm1, gm3, gm4, gm5, gm6 = sp.symbols('g_m1 g_m3 g_m4 g_m5 g_m6', positive=True)
    ro1, ro3, ro4, ro5, ro6 = sp.symbols('r_O1 r_O3 r_O4 r_O5 r_O6', positive=True)
    RL, RM = sp.symbols('R_L R_M', positive=True)
    Vin, It = sp.symbols('V_in I_t')
    VS, VD6, VX, VD1, VF, Iout = sp.symbols('V_S V_D6 V_X V_D1 V_F I_out')

    print("=== P2 (2023-1 기말 Q3): 차동쌍(M3-M6) + PMOS CS(M1) C-V 귀환 (lambda > 0) ===")

    # 1. 차동쌍 + 전류미러 능동부하 (일반 비대칭 -> 대칭 특수화)
    # Tail node S (I_SS 이상적 전류원 -> AC open)
    ID3 = gm3 * (Vin - VS) + (VX - VS) / ro3
    ID4 = gm4 * (VF - VS) + (VD6 - VS) / ro4
    ISD6 = -gm6 * VD6 - VD6 / ro6   # 다이오드 연결 PMOS M6 (V_SG6 = -V_D6, V_SD6 = -V_D6)
    ISD5 = -gm5 * VD6 - VX / ro5    # PMOS M5 (V_SG5 = -V_D6, V_SD5 = -V_X)

    sol_stage1 = sp.solve([
        sp.Eq(ID3 + ID4, 0),
        sp.Eq(ISD6 - ID4, 0),
        sp.Eq(ISD5 - ID3, 0)
    ], (VS, VD6, VX), dict=True)[0]

    sym_subs = {gm4: gm3, ro4: ro3, gm6: gm5, ro6: ro5}
    VX_sym = sp.factor(sp.simplify(sol_stage1[VX].subs(sym_subs)))
    print("\n[1] Stage 1 Differential Pair + Active Mirror Load (Symmetric: gm3=gm4, ro3=ro4, gm5=gm6, ro5=ro6)")
    print("V_X (exact symmetric) =", VX_sym)

    # 공통모드 입력 확인: Vin = Vcm, VF = Vcm 일 때 V_X = 0 인지 확인
    Vcm = sp.Symbol('V_cm')
    VX_cm = sp.simplify(VX_sym.subs({Vin: Vcm, VF: Vcm}))
    assert VX_cm == 0, f"Expected zero CM gain, got {VX_cm}"
    print("Common-mode check (Vin=VF=Vcm => V_X) =", VX_cm)

    # Av1_exact = V_X / (Vin - VF)
    Av1_exact = sp.simplify(sp.expand(VX_sym).coeff(Vin))
    # 표준 근사 (2*gm5*ro5 >> 1 => (1+2*gm5*ro5)/(2*(1+gm5*ro5)) -> 1)
    Av1_approx = -gm3 * (ro3 * ro5 / (ro3 + ro5))
    ratio_Av1 = sp.simplify(Av1_exact / Av1_approx)
    print("A_v1_exact = V_X / (V_in - V_F) =", Av1_exact)
    print("A_v1_approx (g_m5*r_O5 >> 1) =", Av1_approx)
    print("Ratio A_v1_exact / A_v1_approx =", ratio_Av1)

    # 2. 전체 폐루프 직접 소신호 KCL 해석 (Exact)
    # M1 (PMOS CS): S1 = VDD (AC GND), G1 = X, D1 -> Laser(RL) -> VF -> RM -> GND
    # I_out = I_SD1 = -gm1 * VX - VD1 / ro1
    eq_M1 = sp.Eq(Iout + gm1 * VX + VD1 / ro1, 0)
    eq_laser = sp.Eq(VD1 - VF - Iout * RL, 0)
    eq_RM = sp.Eq(VF - Iout * RM, 0)

    sol_full = sp.solve([
        sp.Eq(ID3 + ID4, 0).subs(sym_subs),
        sp.Eq(ISD6 - ID4, 0).subs(sym_subs),
        sp.Eq(ISD5 - ID3, 0).subs(sym_subs),
        eq_M1,
        eq_laser,
        eq_RM
    ], (VS, VD6, VX, VD1, VF, Iout), dict=True)[0]

    A_closed_exact = sp.factor(sp.simplify(sol_full[Iout] / Vin))

    # 3. Razavi C-V 귀환 해석
    # M4 게이트 전류 = 0 이므로 입력 로딩 없음. 출력 루프에서는 R_M이 R_L과 직렬로 유지됨.
    # Open-loop gain (exact 1단 vs approx 1단)
    A_open_exact = sp.simplify((-Av1_exact) * gm1 * ro1 / (ro1 + RL + RM))
    A_open_approx = sp.simplify((-Av1_approx) * gm1 * ro1 / (ro1 + RL + RM))

    Zin_open = sp.oo
    Zout_open = ro1 + RM  # R_L 제거 후 D1 - VF 사이 개루프 출력 임피던스

    K = RM
    L_exact = sp.simplify(K * A_open_exact)
    L_approx = sp.simplify(K * A_open_approx)

    A_closed_fb_exact = sp.factor(sp.simplify(A_open_exact / (1 + L_exact)))
    A_closed_fb_approx = sp.factor(sp.simplify(A_open_approx / (1 + L_approx)))

    assert sp.simplify(A_closed_exact - A_closed_fb_exact) == 0
    print("\n[2] Open-Loop & Closed-Loop Gains (P2 (1) & (2))")
    print("Z_in_open =", Zin_open, "(Z_in_closed = oo)")
    print("Z_out_open (Laser terminals D1-VF, R_L removed) =", Zout_open)
    print("A_open (using exact Av1) =", A_open_exact)
    print("A_open (using standard Av1=-gm3*(ro3||ro5)) =", A_open_approx)
    print("K = V_F / I_out =", K)
    print("Loop gain L = K*A_open (exact Av1) =", L_exact)
    print("Loop gain L = K*A_open (approx Av1) =", L_approx)
    print("A_closed_exact =", A_closed_exact)
    print("A_closed (approx Av1) =", A_closed_fb_approx)
    print("Symbolic check (A_closed_exact - A_closed_fb_exact) =", sp.simplify(A_closed_exact - A_closed_fb_exact))

    # 4. Closed-loop Output Impedance (R_L 제거 후 D1-VF 포트 양단 직접 테스트 소스 vs Blackman vs 교재식)
    VS_t, VD6_t, VX_t, VD1_t, VF_t = sp.symbols('V_S_t V_D6_t V_X_t V_D1_t V_F_t')
    # Vin = 0, It flows into D1 and out of VF; Vt = VD1_t - VF_t
    ID3_t = gm3 * (0 - VS_t) + (VX_t - VS_t) / ro3
    ID4_t = gm3 * (VF_t - VS_t) + (VD6_t - VS_t) / ro3
    ISD6_t = -gm5 * VD6_t - VD6_t / ro5
    ISD5_t = -gm5 * VD6_t - VX_t / ro5

    sol_Zout = sp.solve([
        sp.Eq(ID3_t + ID4_t, 0),
        sp.Eq(ISD6_t - ID4_t, 0),
        sp.Eq(ISD5_t - ID3_t, 0),
        sp.Eq(VF_t / RM + It, 0),
        sp.Eq(-gm1 * VX_t - VD1_t / ro1 + It, 0) # I_SD1 = -It (It enters D1)
    ], (VS_t, VD6_t, VX_t, VD1_t, VF_t), dict=True)[0]

    Zout_closed_exact = sp.simplify((sol_Zout[VD1_t] - sol_Zout[VF_t]) / It)
    Zout_closed_blackman = sp.simplify(Zout_open * (1 + L_exact.subs(RL, 0)))
    Zout_closed_via_total = sp.simplify((Zout_open + RL) * (1 + L_exact) - RL)

    assert sp.simplify(Zout_closed_exact - Zout_closed_blackman) == 0
    assert sp.simplify(Zout_closed_exact - Zout_closed_via_total) == 0

    Zout_closed_approx_exact_port = sp.simplify(Zout_open * (1 + L_approx.subs(RL, 0)))
    Zout_closed_textbook_approx = sp.simplify(Zout_open * (1 + L_approx))

    print("\n[3] Closed-Loop Output Impedance")
    print("Z_out_closed_exact (D1-VF, R_L removed) =", sp.factor(Zout_closed_exact))
    print("  Check (Exact - Blackman) =", sp.simplify(Zout_closed_exact - Zout_closed_blackman))
    print("  Check (Exact - ((Zout_open+RL)*(1+L)-RL)) =", sp.simplify(Zout_closed_exact - Zout_closed_via_total))
    print("Z_out_closed (using Av1_approx, R_L=0 loop gain) =", Zout_closed_approx_exact_port)
    print("  = r_O1*(1 + g_m1*g_m3*(r_O3||r_O5)*R_M) + R_M =", sp.factor(ro1 * (1 + gm1 * (-Av1_approx) * RM) + RM))
    print("Z_out_closed (textbook Zout_open*(1 + K*A_open) with R_L in A_open) =", Zout_closed_textbook_approx)

    # 5. 수치 검증
    vals = {
        gm1: 5e-3, gm3: 2e-3, gm5: 2e-3,
        ro1: 20e3, ro3: 50e3, ro5: 50e3,
        RL: 50.0, RM: 200.0
    }
    print("\n[4] Numerical Verification (gm1=5mS, gm3=gm5=2mS, ro1=20k, ro3=ro5=50k, RL=50, RM=200)")
    print("A_v1_exact =", float(Av1_exact.subs(vals)), ", A_v1_approx =", float(Av1_approx.subs(vals)),
          f"(ratio = {float(ratio_Av1.subs(vals)):.6f})")
    print("A_open (exact Av1) =", float(A_open_exact.subs(vals)), "A/V")
    print("A_open (approx Av1) =", float(A_open_approx.subs(vals)), "A/V")
    print("Z_out_open =", float(Zout_open.subs(vals)), "Ohm")
    print("L (exact Av1) =", float(L_exact.subs(vals)), ", L (approx Av1) =", float(L_approx.subs(vals)))
    print("A_closed (exact) =", float(A_closed_exact.subs(vals)), "A/V")
    print("A_closed (approx Av1) =", float(A_closed_fb_approx.subs(vals)), "A/V")
    print("Z_out_closed (exact port) =", float(Zout_closed_exact.subs(vals)), "Ohm")
    print("Z_out_closed (approx Av1, exact port) =", float(Zout_closed_approx_exact_port.subs(vals)), "Ohm")
    print("Z_out_closed (approx Av1, textbook w/ RL) =", float(Zout_closed_textbook_approx.subs(vals)), "Ohm")

    # KCL 잔차 확인
    s = {k: float(v.subs(vals).subs(Vin, 1.0)) for k, v in sol_full.items()}
    res_S = abs(vals[gm3]*(1.0 - s[VS]) + (s[VX] - s[VS])/vals[ro3] + vals[gm3]*(s[VF] - s[VS]) + (s[VD6] - s[VS])/vals[ro3])
    res_D6 = abs((-vals[gm5]*s[VD6] - s[VD6]/vals[ro5]) - (vals[gm3]*(s[VF] - s[VS]) + (s[VD6] - s[VS])/vals[ro3]))
    res_X = abs((-vals[gm5]*s[VD6] - s[VX]/vals[ro5]) - (vals[gm3]*(1.0 - s[VS]) + (s[VX] - s[VS])/vals[ro3]))
    res_M1 = abs(s[Iout] + vals[gm1]*s[VX] + s[VD1]/vals[ro1])
    res_L = abs(s[VD1] - s[VF] - s[Iout]*vals[RL])
    res_RM = abs(s[VF] - s[Iout]*vals[RM])
    max_res = max(res_S, res_D6, res_X, res_M1, res_L, res_RM)
    print(f"Max KCL/KVL numerical residual = {max_res:.3e}")
    assert max_res < 1e-12

if __name__ == "__main__":
    main()
