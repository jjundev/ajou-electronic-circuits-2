import os
import sympy as sp

def main():
    s = sp.Symbol('s')
    V_in, V_X, V_out = sp.symbols('V_in V_X V_out')
    R_S, g_m1, r_o1, r_o2 = sp.symbols('R_S g_m1 r_o1 r_o2', positive=True)
    C_GS1, C_GD1, C_DB1 = sp.symbols('C_GS1 C_GD1 C_DB1', positive=True)
    C_GD2, C_DB2 = sp.symbols('C_GD2 C_DB2', positive=True)

    # Fig 11.33(a): NMOS M1 CS driver, PMOS M2 current-source load (G2=V_b=AC GND, S2=B2=V_DD=AC GND)
    # C_GS2 is shorted between AC GND and AC GND.
    # C_GD2 and C_DB2 are from V_out to AC GND.
    # Raw KCL at X (gate of M1) and Y (V_out):
    kcl_X = sp.Eq((V_X - V_in) / R_S + s * C_GS1 * V_X + s * C_GD1 * (V_X - V_out), 0)
    kcl_Y = sp.Eq(
        s * C_GD1 * (V_out - V_X)
        + g_m1 * V_X
        + (1 / r_o1 + 1 / r_o2 + s * (C_DB1 + C_DB2 + C_GD2)) * V_out,
        0
    )

    sol = sp.solve([kcl_X, kcl_Y], [V_X, V_out])
    H_raw = sp.cancel(sol[V_out] / V_in)
    num_raw, den_raw = sp.fraction(H_raw)

    # Normalize denominator constant term to 1 -> 1 + b*s + a*s^2
    den_poly = sp.Poly(den_raw, s)
    c0 = den_poly.eval(0)
    den_norm = sp.collect(sp.expand(den_raw / c0), s)
    b_raw = sp.simplify(den_norm.coeff(s, 1))
    a_raw = sp.simplify(den_norm.coeff(s, 2))

    # Compare with unified model (R_out = r_o1 || r_o2, C_out = C_DB1 + C_DB2 + C_GD2)
    R_out_sym = sp.Symbol('R_out', positive=True)
    C_out_sym = sp.Symbol('C_out', positive=True)
    R_out_expr = (r_o1 * r_o2) / (r_o1 + r_o2)
    C_out_expr = C_DB1 + C_DB2 + C_GD2

    b_uni = (1 + g_m1 * R_out_sym) * C_GD1 * R_S + R_S * C_GS1 + R_out_sym * (C_GD1 + C_out_sym)
    a_uni = R_S * R_out_sym * (C_GS1 * C_GD1 + C_out_sym * C_GD1 + C_GS1 * C_out_sym)

    assert sp.simplify(b_raw - b_uni.subs({R_out_sym: R_out_expr, C_out_sym: C_out_expr})) == 0
    assert sp.simplify(a_raw - a_uni.subs({R_out_sym: R_out_expr, C_out_sym: C_out_expr})) == 0

    # Dominant pole approximation: wp1 = 1/b, wp2 = b/a
    wp1 = sp.simplify(1 / b_uni)
    wp2 = sp.simplify(b_uni / a_uni)

    # Check simplified form of wp2 divided by R_S * R_out
    wp2_div = sp.collect(sp.expand(b_uni / a_uni), [1 / R_S, 1 / R_out_sym])

    # Numerical sanity check (typical CMOS numbers where |wp1| << |wp2|)
    subs_num = {
        R_S: 1000,
        g_m1: 1e-3,
        R_out_sym: 50e3,  # |A_v| = 50
        C_GS1: 20e-15,
        C_GD1: 5e-15,
        C_out_sym: 15e-15,
    }
    b_n = float(b_uni.subs(subs_num))
    a_n = float(a_uni.subs(subs_num))
    wp1_dom_n = 1.0 / b_n
    wp2_dom_n = b_n / a_n
    s_roots = [abs(float(r)) for r in sp.solve(a_n * s**2 + b_n * s + 1, s)]
    s_roots.sort()
    rel_err_p1 = abs(wp1_dom_n - s_roots[0]) / s_roots[0]
    rel_err_p2 = abs(wp2_dom_n - s_roots[1]) / s_roots[1]

    lines = [
        "=== P8 (E11.17): 전류원 부하 CS 단(Fig 11.33a)의 주극점 근사 독립 검산 ===",
        "원시 KCL 직접 해석과 통합 모델 (1 + b*s + a*s^2) 완전 일치 검증 통과.",
        "",
        "[1] 소신호 커패시턴스 및 부하 저항 (R_out = r_o1 || r_o2, C_out = C_DB1 + C_DB2 + C_GD2):",
        "  M2(PMOS)의 게이트(V_b)와 소스(V_DD)는 모두 AC 접지이므로 C_GS2는 단락됨.",
        "  출력 노드에서 접지로 연결되는 총 커패시턴스: C_DB1 + C_DB2 + C_GD2",
        "  출력 저항: R_out = r_o1 || r_o2",
        "",
        "[2] 전달함수 분모 (a*s^2 + b*s + 1) 계수:",
        "  b = R_S*C_GS1 + [1 + g_m1*(r_o1||r_o2)]*R_S*C_GD1 + (r_o1||r_o2)*(C_GD1 + C_DB1 + C_DB2 + C_GD2)",
        "  a = R_S*(r_o1||r_o2)*[C_GS1*C_GD1 + C_GD1*(C_DB1+C_DB2+C_GD2) + C_GS1*(C_DB1+C_DB2+C_GD2)]",
        "",
        "[3] 주극점 근사 (|omega_p1| << |omega_p2|):",
        f"  omega_p1 = 1 / b = {wp1}",
        f"           (단, R_out = r_o1||r_o2, C_out = C_DB1 + C_DB2 + C_GD2)",
        f"  omega_p2 = b / a = {wp2}",
        "           = [(C_GS1+C_GD1)/(r_o1||r_o2) + g_m1*C_GD1 + (C_GD1+C_DB1+C_DB2+C_GD2)/R_S] / [C_GS1*C_GD1 + C_GD1*C_out + C_GS1*C_out]",
        "  (고이득 g_m1*(r_o1||r_o2) >> 1 가정 시 첫째 항 (C_GS1+C_GD1)/(r_o1||r_o2) << g_m1*C_GD1 로 생략 가능)",
        "",
        "[4] 수치 sanity check (R_S=1 kOhm, g_m1=1 mS, r_o1||r_o2=50 kOhm, C_GS1=20 fF, C_GD1=5 fF, C_out=15 fF):",
        f"  주극점 근사: wp1 = {wp1_dom_n:.6e} rad/s, wp2 = {wp2_dom_n:.6e} rad/s",
        f"  정확 이차근: wp1 = {s_roots[0]:.6e} rad/s, wp2 = {s_roots[1]:.6e} rad/s",
        f"  상대오차: err(wp1) = {rel_err_p1:.4%}, err(wp2) = {rel_err_p2:.4%}",
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p8-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
