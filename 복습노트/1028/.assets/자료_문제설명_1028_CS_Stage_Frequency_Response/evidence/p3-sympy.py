import os
import sympy as sp

def main():
    # Symbols
    R_S, I_C1, V_T, beta, V_An, V_Ap = sp.symbols('R_S I_C1 V_T beta V_An V_Ap', positive=True)
    C_pi1, C_mu1, C_CS1, C_mu2, C_CS2 = sp.symbols('C_pi1 C_mu1 C_CS1 C_mu2 C_CS2', positive=True)

    # Small-signal parameters (Q1 NPN active driver, Q2 PNP current source load: B2=V_b=AC GND, E2=V_CC=AC GND)
    g_m1 = I_C1 / V_T
    r_pi1 = beta / g_m1
    r_o1 = V_An / I_C1
    r_o2 = V_Ap / I_C1  # |I_C2| = I_C1

    R_in = (R_S * r_pi1) / (R_S + r_pi1)
    R_out = (r_o1 * r_o2) / (r_o1 + r_o2)
    A_v = -g_m1 * R_out

    # Numerical parameter substitution
    subs_num = {
        R_S: sp.Integer(10000),
        I_C1: sp.Rational(5, 10000),  # 0.5 mA
        V_T: sp.Rational(25, 1000),   # 25 mV
        beta: sp.Integer(200),
        V_An: sp.Integer(5),
        V_Ap: sp.Integer(5),
    }

    gm1_n = g_m1.subs(subs_num)
    rpi1_n = r_pi1.subs(subs_num)
    ro1_n = r_o1.subs(subs_num)
    ro2_n = r_o2.subs(subs_num)
    Rin_n = R_in.subs(subs_num)
    Rout_n = R_out.subs(subs_num)
    Av_n = A_v.subs(subs_num)

    # Miller theorem
    C_in_Miller = sp.simplify(C_pi1 + (1 - Av_n) * C_mu1)
    C_out_Miller_exact = sp.simplify(C_CS1 + C_CS2 + C_mu2 + (1 - 1 / Av_n) * C_mu1)
    C_out_Miller_approx = C_CS1 + C_CS2 + C_mu2 + C_mu1

    omega_p_in = sp.simplify(1 / (Rin_n * C_in_Miller))
    f_p_in = sp.simplify(omega_p_in / (2 * sp.pi))

    omega_p_out_exact = sp.simplify(1 / (Rout_n * C_out_Miller_exact))
    f_p_out_exact = sp.simplify(omega_p_out_exact / (2 * sp.pi))

    omega_p_out_approx = sp.simplify(1 / (Rout_n * C_out_Miller_approx))
    f_p_out_approx = sp.simplify(omega_p_out_approx / (2 * sp.pi))

    # Also build exact 2-node KCL transfer function (no Miller) to check dominant-pole structure
    s, V_in, V_X, V_out = sp.symbols('s V_in V_X V_out')
    C_out_gnd = C_CS1 + C_CS2 + C_mu2
    kcl_X = (V_X - V_in) / Rin_n - V_in * 0  # wait: Thevenin reduction V_Thev = V_in * r_pi1/(R_S+r_pi1)
    # Better write unreduced KCL at B1 (node X) and C1=C2 (node Y=V_out):
    eq_X = sp.Eq((V_X - V_in) / R_S + V_X / r_pi1 + s * C_pi1 * V_X + s * C_mu1 * (V_X - V_out), 0)
    eq_Y = sp.Eq(s * C_mu1 * (V_out - V_X) + (1 / R_out + s * C_out_gnd) * V_out + g_m1 * V_X, 0)
    sol_tf = sp.solve([eq_X.subs(subs_num), eq_Y.subs(subs_num)], [V_X, V_out])
    H_s = sp.simplify(sol_tf[V_out] / V_in)
    num_H, den_H = sp.fraction(sp.cancel(H_s))
    den_poly = sp.Poly(den_H, s)
    # Normalize constant term to 1
    c0 = den_poly.eval(0)
    den_norm = sp.collect(sp.expand(den_H / c0), s)
    b_coeff = sp.simplify(den_norm.coeff(s, 1))
    a_coeff = sp.simplify(den_norm.coeff(s, 2))

    lines = [
        "=== P3 (2021-1_기말-Q2): pnp 전류원 부하 CE 단의 입력·출력 극점 독립 검산 ===",
        "",
        "[1] 소신호 파라미터 계산 (I_C1 = |I_C2| = 0.5 mA, V_T = 25 mV, beta = 200, V_An=V_Ap=5 V):",
        f"  g_m1 = I_C1 / V_T = {float(gm1_n)*1e3:.4f} mS (1/{int(1/gm1_n)} S)",
        f"  r_pi1 = beta / g_m1 = {float(rpi1_n)/1e3:.4f} kOhm",
        f"  r_o1 = V_An / I_C1 = {float(ro1_n)/1e3:.4f} kOhm",
        f"  r_o2 = V_Ap / I_C2 = {float(ro2_n)/1e3:.4f} kOhm",
        f"  R_in = R_S || r_pi1 = {float(Rin_n)/1e3:.4f} kOhm ({Rin_n} ohm)",
        f"  R_out = r_o1 || r_o2 = {float(Rout_n)/1e3:.4f} kOhm ({Rout_n} ohm)",
        f"  저주파 이득 A_v = -g_m1 * (r_o1 || r_o2) = {Av_n}",
        "  (Q2의 베이스(V_b)와 이미터(V_CC)가 모두 AC 접지이므로 v_pi2=0, C_pi2와 r_pi2는 단락되어 극점에 기여하지 않음)",
        "",
        "[2] 밀러 정리에 의한 입력·출력 노드 극점:",
        f"  C_in = {C_in_Miller}",
        f"  omega_p,in = {omega_p_in}  [rad/s]",
        f"  f_p,in     = {f_p_in}  [Hz]",
        f"  C_out (exact Miller 1-1/A_v = 101/100) = {C_out_Miller_exact}",
        f"  omega_p,out (exact Miller) = {omega_p_out_exact}  [rad/s] = 1 / (5000*(1.01*C_mu1 + C_mu2 + C_CS1 + C_CS2))",
        f"  f_p,out     (exact Miller) = {f_p_out_exact}  [Hz]",
        f"  [참고: 1-1/A_v ~ 1 근사 시] C_out = {C_out_Miller_approx}, omega_p,out = {omega_p_out_approx} [rad/s], f_p,out = {f_p_out_approx} [Hz]",
        "",
        "[3] KCL 직접 해석 전달함수 정규화 분모 (1 + b*s + a*s^2) 검증:",
        f"  b = {sp.factor(b_coeff)}",
        f"  a = {sp.factor(a_coeff)}",
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p3-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
