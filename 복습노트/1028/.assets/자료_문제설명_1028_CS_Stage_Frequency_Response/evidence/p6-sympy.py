import os
import sympy as sp

def main():
    s = sp.Symbol('s')
    V_in, V_X, V_out = sp.symbols('V_in V_X V_out')
    R_S, g_m1, g_m2, r_o1, r_o2 = sp.symbols('R_S g_m1 g_m2 r_o1 r_o2', positive=True)
    C_GS1, C_GD1, C_DB1 = sp.symbols('C_GS1 C_GD1 C_DB1', positive=True)
    C_GS2, C_GD2, C_DB2 = sp.symbols('C_GS2 C_GD2 C_DB2', positive=True)

    # Raw KCL without Miller's theorem:
    # Node X (common gates of M1 and M2):
    #   S1=GND, S2=V_DD=AC GND, so C_GS1 and C_GS2 are both from X to AC GND.
    #   C_GD1 and C_GD2 are both between X and V_out.
    kcl_X = sp.Eq(
        (V_X - V_in) / R_S
        + s * (C_GS1 + C_GS2) * V_X
        + s * (C_GD1 + C_GD2) * (V_X - V_out),
        0
    )

    # Node Y (V_out):
    #   M1 current leaving V_out to GND: g_m1 * V_X + V_out / r_o1 + s * C_DB1 * V_out
    #   M2 (PMOS, S2=AC GND): v_sg2 = -V_X, current from S2 to D2(V_out) = g_m2 * (-V_X),
    #     so current LEAVING V_out to AC GND via M2 channel = +g_m2 * V_X + V_out / r_o2 + s * C_DB2 * V_out
    kcl_Y = sp.Eq(
        s * (C_GD1 + C_GD2) * (V_out - V_X)
        + (g_m1 + g_m2) * V_X
        + (1 / r_o1 + 1 / r_o2 + s * (C_DB1 + C_DB2)) * V_out,
        0
    )

    sol = sp.solve([kcl_X, kcl_Y], [V_X, V_out])
    H_raw = sp.cancel(sol[V_out] / V_in)
    num_raw, den_raw = sp.fraction(H_raw)

    # Express in terms of R_out = r_o1 || r_o2, g_m = g_m1 + g_m2, C_in, C_XY, C_out
    R_out_sym, g_m_sym, C_in_sym, C_XY_sym, C_out_sym = sp.symbols(
        'R_out g_m C_in C_XY C_out', positive=True
    )
    R_out_expr = (r_o1 * r_o2) / (r_o1 + r_o2)
    g_m_expr = g_m1 + g_m2
    C_in_expr = C_GS1 + C_GS2
    C_XY_expr = C_GD1 + C_GD2
    C_out_expr = C_DB1 + C_DB2

    # Standard unified form (Razavi Eq. 11.73-11.75)
    a_unified = R_S * R_out_sym * (C_in_sym * C_XY_sym + C_out_sym * C_XY_sym + C_in_sym * C_out_sym)
    b_unified = (1 + g_m_sym * R_out_sym) * C_XY_sym * R_S + R_S * C_in_sym + R_out_sym * (C_XY_sym + C_out_sym)
    H_unified = ((C_XY_sym * s - g_m_sym) * R_out_sym) / (a_unified * s**2 + b_unified * s + 1)

    H_unified_sub = H_unified.subs({
        R_out_sym: R_out_expr,
        g_m_sym: g_m_expr,
        C_in_sym: C_in_expr,
        C_XY_sym: C_XY_expr,
        C_out_sym: C_out_expr,
    })

    diff = sp.simplify(H_raw - H_unified_sub)
    assert diff == 0, f"Mismatch: {diff}"

    # Also compute DC gain and RHP zero
    dc_gain = sp.simplify(H_raw.subs(s, 0))
    zero_s = sp.solve(sp.Eq(num_raw, 0), s)[0]
    zero_s_clean = sp.simplify(zero_s)

    # Normalize den_raw so constant term = 1
    den_poly = sp.Poly(den_raw, s)
    c0 = den_poly.eval(0)
    den_norm = sp.collect(sp.expand(den_raw / c0), s)
    num_norm = sp.collect(sp.expand(num_raw / c0), s)

    a_expanded = sp.factor(den_norm.coeff(s, 2))
    b_expanded = sp.collect(den_norm.coeff(s, 1), R_S)

    lines = [
        "=== P6 (P11.44): 게이트를 묶은 NMOS-PMOS 단(Fig 11.86) 전달함수 직접 해석 ===",
        "직접 KCL 풀이와 통합 모델(Eq. 11.73) 대조 결과: diff == 0 (완전 일치)",
        "",
        "[1] 등가 소자 대응:",
        "  R_Thev = R_S",
        "  R_out  = r_o1 || r_o2 = (r_o1*r_o2)/(r_o1+r_o2)",
        "  g_m,tot = g_m1 + g_m2",
        "  C_in   = C_GS1 + C_GS2",
        "  C_XY   = C_GD1 + C_GD2",
        "  C_out  = C_DB1 + C_DB2",
        "",
        "[2] 전달함수 H(s) = V_out(s) / V_in(s):",
        "  H(s) = ((C_GD1 + C_GD2)*s - (g_m1 + g_m2))*(r_o1 || r_o2) / (a*s^2 + b*s + 1)",
        "  여기서:",
        "    a = R_S*(r_o1||r_o2)*((C_GS1+C_GS2)*(C_GD1+C_GD2) + (C_DB1+C_DB2)*(C_GD1+C_GD2) + (C_GS1+C_GS2)*(C_DB1+C_DB2))",
        "    b = (1 + (g_m1+g_m2)*(r_o1||r_o2))*(C_GD1+C_GD2)*R_S + R_S*(C_GS1+C_GS2) + (r_o1||r_o2)*(C_GD1+C_GD2+C_DB1+C_DB2)",
        "",
        "[3] SymPy 원시 전개 식 확인:",
        f"  정규화 분자: {num_norm}",
        f"  a (s^2 계수): {a_expanded}",
        f"  b (s^1 계수): {b_expanded}",
        f"  저주파 이득 H(0): {dc_gain}",
        f"  우반면 영점 s_z: {zero_s_clean}",
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p6-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
