import os
import sympy as sp

def main():
    R_S = sp.Symbol('R_S', positive=True)
    g_m1, g_m2, g_mb2 = sp.symbols('g_m1 g_m2 g_mb2', positive=True)
    r_o1, r_o2 = sp.symbols('r_o1 r_o2', positive=True)
    C_GS1, C_GD1, C_DB1 = sp.symbols('C_GS1 C_GD1 C_DB1', positive=True)
    C_GS2, C_GD2, C_DB2, C_SB2 = sp.symbols('C_GS2 C_GD2 C_DB2 C_SB2', positive=True)

    # Helper for parallel resistance
    def par(*rs):
        return 1 / sum(1 / r for r in rs)

    # --- Circuit (a): NMOS M1 CS + Diode-connected PMOS M2 load (G2=D2=V_out, S2=B2=V_DD=AC GND) ---
    # Check low-freq gain via KCL at V_out (ignoring bridging cap for Miller A_v)
    R_out_a = sp.simplify(par(1 / g_m2, r_o1, r_o2))
    A_v_a = -g_m1 * R_out_a
    C_in_a = C_GS1 + (1 - A_v_a) * C_GD1
    C_out_a = C_DB1 + C_DB2 + C_GS2 + (1 - 1 / A_v_a) * C_GD1  # C_GD2, C_SB2 shorted
    wp_in_a = 1 / (R_S * C_in_a)
    wp_out_a = 1 / (R_out_a * C_out_a)

    # --- Circuit (b): NMOS M1 CS + Diode-connected NMOS M2 load (G2=D2=V_DD=AC GND, S2=V_out, B2=GND) ---
    # With body effect g_mb2 and C_SB2 (and also check g_mb2=0, C_SB2=0 case)
    R_out_b_body = sp.simplify(par(1 / (g_m2 + g_mb2), r_o1, r_o2))
    A_v_b_body = -g_m1 * R_out_b_body
    C_in_b_body = C_GS1 + (1 - A_v_b_body) * C_GD1
    C_out_b_body = C_DB1 + C_GS2 + C_SB2 + (1 - 1 / A_v_b_body) * C_GD1  # C_GD2, C_DB2 shorted
    wp_in_b_body = 1 / (R_S * C_in_b_body)
    wp_out_b_body = 1 / (R_out_b_body * C_out_b_body)

    R_out_b_nobody = sp.simplify(par(1 / g_m2, r_o1, r_o2))
    A_v_b_nobody = -g_m1 * R_out_b_nobody
    wp_in_b_nobody = 1 / (R_S * (C_GS1 + (1 - A_v_b_nobody) * C_GD1))
    wp_out_b_nobody = 1 / (R_out_b_nobody * (C_DB1 + C_GS2 + C_SB2 + (1 - 1 / A_v_b_nobody) * C_GD1))

    # --- Circuit (c): PMOS M2 CS driver (G2 via R_S to V_in, S2=B2=V_DD=AC GND, D2=V_out) + NMOS M1 current source load (G1=V_b=AC GND, S1=B1=GND, D1=V_out) ---
    R_out_c = sp.simplify(par(r_o1, r_o2))
    A_v_c = -g_m2 * R_out_c
    C_in_c = C_GS2 + (1 - A_v_c) * C_GD2
    C_out_c = C_DB1 + C_GD1 + C_DB2 + (1 - 1 / A_v_c) * C_GD2  # C_GS1, C_SB1, C_SB2 shorted
    wp_in_c = 1 / (R_S * C_in_c)
    wp_out_c = 1 / (R_out_c * C_out_c)

    # Verify DC gains directly by KCL
    V_X, V_out = sp.symbols('V_X V_out')
    # (a) KCL at V_out: g_m1*V_X + V_out/r_o1 + V_out/r_o2 + g_m2*V_out = 0
    Av_a_kcl = sp.simplify(sp.solve(sp.Eq(g_m1 * V_X + V_out * (1/r_o1 + 1/r_o2 + g_m2), 0), V_out)[0] / V_X)
    # (b) KCL at V_out: g_m1*V_X + V_out/r_o1 + V_out/r_o2 + (g_m2 + g_mb2)*V_out = 0
    Av_b_kcl = sp.simplify(sp.solve(sp.Eq(g_m1 * V_X + V_out * (1/r_o1 + 1/r_o2 + g_m2 + g_mb2), 0), V_out)[0] / V_X)
    # (c) KCL at V_out: -g_m2*v_sg2 = -g_m2*(-V_X) -> Wait: current into V_out from S2 to D2 is g_m2*v_sg2 = -g_m2*V_X, leaving via r_o1||r_o2: -g_m2*V_X = V_out*(1/r_o1+1/r_o2)
    Av_c_kcl = sp.simplify(sp.solve(sp.Eq(-g_m2 * V_X, V_out * (1/r_o1 + 1/r_o2)), V_out)[0] / V_X)

    assert sp.simplify(Av_a_kcl - A_v_a) == 0
    assert sp.simplify(Av_b_kcl - A_v_b_body) == 0
    assert sp.simplify(Av_c_kcl - A_v_c) == 0

    lines = [
        "=== P4 (P11.38): 부하가 다른 세 CS 단의 밀러 입력·출력 극점 독립 검산 ===",
        "모든 회로에 대해 저주파 이득을 KCL로 검증 완료 (Av_kcl == Av_formula).",
        "",
        "[회로 (a)] NMOS M1(CS) + 다이오드 연결 PMOS M2 부하 (G2=D2=V_out, S2=B2=V_DD=AC GND):",
        f"  R_out = (1/g_m2) || r_o1 || r_o2 = {R_out_a}",
        f"  A_v   = {A_v_a}",
        f"  C_in  = {C_in_a}",
        f"  C_out = {C_out_a}   (C_GD2, C_SB2는 단락; |A_v|>>1이면 1-1/A_v ~ 1)",
        f"  omega_p,in  = {wp_in_a}",
        f"  omega_p,out = {wp_out_a}",
        "",
        "[회로 (b)] NMOS M1(CS) + 다이오드 연결 NMOS M2 부하 (G2=D2=V_DD=AC GND, S2=V_out, B2=GND):",
        f"  (기판 효과 g_mb2 포함 시) R_out = 1/(g_m2+g_mb2) || r_o1 || r_o2 = {R_out_b_body}",
        f"  A_v   = {A_v_b_body}",
        f"  C_in  = {C_in_b_body}",
        f"  C_out = {C_out_b_body}   (C_GD2, C_DB2는 AC GND에 양단이 묶여 단락, 대신 C_SB2가 V_out에 연결)",
        f"  omega_p,in  = {wp_in_b_body}",
        f"  omega_p,out = {wp_out_b_body}",
        f"  [기판 효과 g_mb2=0 무시 시] R_out = {R_out_b_nobody}, omega_p,in = {wp_in_b_nobody}, omega_p,out = {wp_out_b_nobody}",
        "",
        "[회로 (c)] PMOS M2(CS 입력단) + NMOS M1 전류원 부하 (G1=V_b=AC GND, S1=B1=GND):",
        f"  R_out = r_o1 || r_o2 = {R_out_c}",
        f"  A_v   = {A_v_c}",
        f"  C_in  = {C_in_c}",
        f"  C_out = {C_out_c}   (C_GS1, C_SB1, C_SB2는 단락)",
        f"  omega_p,in  = {wp_in_c}",
        f"  omega_p,out = {wp_out_c}",
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p4-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
