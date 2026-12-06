import os
import math
import sympy as sp

def main():
    # Parameters
    R_S = sp.Integer(200)
    R_D = sp.Integer(1000)
    I_D1 = sp.Rational(1, 1000)      # 1 mA
    V_ov = sp.Rational(200, 1000)    # 200 mV
    C_GS = sp.Rational(50, 10**15)   # 50 fF
    C_GD = sp.Rational(10, 10**15)   # 10 fF
    C_DB = sp.Rational(15, 10**15)   # 15 fF

    # lambda = 0 (neglect channel-length modulation)
    g_m = 2 * I_D1 / V_ov  # 10 mS = 1/100 S
    A_v = -g_m * R_D       # -10

    # (a) Miller's approximation
    C_in_M = C_GS + (1 - A_v) * C_GD
    C_out_M_exact = C_DB + (1 - 1 / A_v) * C_GD
    C_out_M_approx = C_DB + C_GD  # |A_v| >> 1 approx

    wp_in_M = 1 / (R_S * C_in_M)
    wp_out_M_ex = 1 / (R_D * C_out_M_exact)
    wp_out_M_ap = 1 / (R_D * C_out_M_approx)

    # (b) Exact transfer function Eq. (11.73)-(11.75) AND verify via raw KCL!
    s, V_in, V_X, V_out = sp.symbols('s V_in V_X V_out')
    eq_X = sp.Eq((V_X - V_in) / R_S + s * C_GS * V_X + s * C_GD * (V_X - V_out), 0)
    eq_Y = sp.Eq(s * C_GD * (V_out - V_X) + g_m * V_X + (1 / R_D + s * C_DB) * V_out, 0)
    sol_kcl = sp.solve([eq_X, eq_Y], [V_X, V_out])
    H_kcl = sp.cancel(sol_kcl[V_out] / V_in)

    # Eq. (11.73)-(11.75)
    a_1174 = R_S * R_D * (C_GS * C_GD + C_DB * C_GD + C_GS * C_DB)
    b_1175 = (1 + g_m * R_D) * C_GD * R_S + R_S * C_GS + R_D * (C_GD + C_DB)
    H_1173 = ((C_GD * s - g_m) * R_D) / (a_1174 * s**2 + b_1175 * s + 1)

    assert sp.simplify(H_kcl - H_1173) == 0

    # Solve exact poles
    roots = sp.solve(sp.Eq(a_1174 * s**2 + b_1175 * s + 1, 0), s)
    poles_mag_exact = sorted([-r for r in roots], key=lambda x: float(x))
    wp1_ex = poles_mag_exact[0]
    wp2_ex = poles_mag_exact[1]

    # Residual check on quadratic equation
    res1 = float(abs((a_1174 * (-wp1_ex)**2 + b_1175 * (-wp1_ex) + 1).evalf()))
    res2 = float(abs((a_1174 * (-wp2_ex)**2 + b_1175 * (-wp2_ex) + 1).evalf()))

    # Dominant pole approximation for comparison
    wp1_dom = 1 / b_1175
    wp2_dom = b_1175 / a_1174

    def fmt_freq(w_expr):
        w = float(w_expr.evalf())
        f = w / (2 * math.pi)
        return f"{w:.6e} rad/s ({w/1e9:.4f} Grad/s)  |  f = {f/1e9:.4f} GHz"

    lines = [
        "=== P7 (P11.39): CS 단의 밀러 근사와 정확한 극점 비교 독립 검산 ===",
        f"소자값: R_S=200 ohm, R_D=1 kOhm, I_D1=1 mA, V_ov=200 mV, C_GS=50 fF, C_GD=10 fF, C_DB=15 fF, lambda=0",
        f"g_m = 2*I_D1 / (V_GS - V_TH) = {float(g_m)*1e3:.2f} mS, 저주파 이득 A_v = -g_m*R_D = {float(A_v):.2f}",
        "",
        "(a) 밀러 근사 결과:",
        f"  C_in  = C_GS + (1 - A_v)*C_GD = {float(C_in_M)*1e15:.2f} fF",
        f"  C_out (exact 1-1/A_v=1.1) = {float(C_out_M_exact)*1e15:.2f} fF  |  (approx C_DB+C_GD) = {float(C_out_M_approx)*1e15:.2f} fF",
        f"  omega_p,in  = {fmt_freq(wp_in_M)}",
        f"  omega_p,out (exact 1-1/Av) = {fmt_freq(wp_out_M_ex)}",
        f"  omega_p,out (approx 1)     = {fmt_freq(wp_out_M_ap)}",
        "",
        "(b) 식 (11.73)-(11.75) (원시 KCL 직접 검증 통과):",
        f"  a = {float(a_1174):.6e} s^2 ({float(a_1174)*1e24:.2f} ps^2)",
        f"  b = {float(b_1175):.6e} s ({float(b_1175)*1e12:.2f} ps)",
        f"  정확 극점 기호식: s_p1,2 = (-57 +/- sqrt(2129)) / (560 ps)",
        f"  omega_p1 (exact) = {fmt_freq(wp1_ex)}   [residual = {res1:.2e}]",
        f"  omega_p2 (exact) = {fmt_freq(wp2_ex)}   [residual = {res2:.2e}]",
        f"  [참고: 주극점 근사] omega_p1 ~ 1/b = {fmt_freq(wp1_dom)}, omega_p2 ~ b/a = {fmt_freq(wp2_dom)}",
        "",
        "(c) 비교 및 원인 분석:",
        f"  wp1_exact / wp_in_Miller  = {float(wp1_ex/wp_in_M):.4f}  (밀러 입력 극점이 정확 저주파 극점보다 {(float(wp_in_M/wp1_ex)-1)*100:.1f}% 과대평가 / 정확 극점이 {(1-float(wp1_ex/wp_in_M))*100:.1f}% 더 낮음)",
        f"  wp2_exact / wp_out_Miller(exact) = {float(wp2_ex/wp_out_M_ex):.4f}  (정확 고주파 극점이 밀러 출력 극점보다 {float(wp2_ex/wp_out_M_ex):.2f}배 더 높음)",
        f"  이유: 밀러 근사에서는 입력 시간상수(32 ps)와 출력 시간상수(26 ps)가 거의 같아(극점 간격 ~1.23배),",
        f"        출력 노드가 입력 극점 주파수 부근에서 이미 감쇠하므로 저주파 이득 A_v=-10을 가정하는 밀러 정리가 부정확해지고,",
        f"        실제 회로에서는 극점 분리(pole splitting)가 일어나 wp1은 더 낮아지고 wp2는 훨씬 높아진다."
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p7-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
