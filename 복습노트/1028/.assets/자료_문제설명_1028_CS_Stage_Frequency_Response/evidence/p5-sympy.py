import os
import math
import sympy as sp

def solve_p5_for_vt(V_T_val, label):
    R_B, R_C, I_C, V_T = sp.symbols('R_B R_C I_C V_T', positive=True)
    C_pi, C_mu, C_CS = sp.symbols('C_pi C_mu C_CS', positive=True)
    f_pin, f_pout = sp.symbols('f_pin f_pout', positive=True)

    g_m = I_C / V_T
    A_v = -g_m * R_C  # r_pi -> inf, V_A -> inf

    # Miller equations
    # f_pout = 1 / (2*pi*R_C * (C_CS + (1 - 1/A_v)*C_mu))
    # f_pin  = 1 / (2*pi*R_B * (C_pi + (1 - A_v)*C_mu))
    eq_out = sp.Eq(1 / (2 * sp.pi * R_C * (C_CS + (1 - 1 / A_v) * C_mu)), f_pout)
    eq_in = sp.Eq(1 / (2 * sp.pi * R_B * (C_pi + (1 - A_v) * C_mu)), f_pin)

    # Symbolic closed-form solve
    RC_sol = sp.simplify(sp.solve(eq_out, R_C)[0])
    RB_sol = sp.simplify(sp.solve(eq_in.subs(R_C, RC_sol), R_B)[0])

    subs_num = {
        I_C: sp.Rational(1, 1000),
        V_T: V_T_val,
        C_pi: sp.Rational(20, 10**15),
        C_mu: sp.Rational(5, 10**15),
        C_CS: sp.Rational(10, 10**15),
        f_pin: sp.Integer(500 * 10**6),
        f_pout: sp.Integer(2 * 10**9),
    }

    RC_exact = float(RC_sol.subs(subs_num))
    RB_exact = float(RB_sol.subs(subs_num))
    gm_num = float(g_m.subs(subs_num))
    Av_max = gm_num * RC_exact

    # Fixed-point iteration starting from |A_v| -> inf (C_out^(0) = C_CS + C_mu)
    C_mu_f = 5e-15
    C_CS_f = 10e-15
    C_pi_f = 20e-15
    f_in_f = 500e6
    f_out_f = 2e9

    iter_log = []
    C_out_cur = C_CS_f + C_mu_f
    RC_cur = 1.0 / (2.0 * math.pi * f_out_f * C_out_cur)
    iter_log.append((0, RC_cur, gm_num * RC_cur, C_out_cur))
    for k in range(1, 6):
        C_out_cur = C_CS_f + (1.0 + 1.0 / (gm_num * RC_cur)) * C_mu_f
        RC_cur = 1.0 / (2.0 * math.pi * f_out_f * C_out_cur)
        iter_log.append((k, RC_cur, gm_num * RC_cur, C_out_cur))

    RB_iter = 1.0 / (2.0 * math.pi * f_in_f * (C_pi_f + (1.0 + gm_num * RC_cur) * C_mu_f))

    # Residuals check
    f_out_check = 1.0 / (2.0 * math.pi * RC_exact * (C_CS_f + (1.0 + 1.0 / (gm_num * RC_exact)) * C_mu_f))
    f_in_check = 1.0 / (2.0 * math.pi * RB_exact * (C_pi_f + (1.0 + gm_num * RC_exact) * C_mu_f))
    res_out = abs(f_out_check - f_out_f) / f_out_f
    res_in = abs(f_in_check - f_in_f) / f_in_f

    out = [
        f"--- Case {label} (V_T = {float(V_T_val)*1000:.1f} mV, g_m = {gm_num*1e3:.4f} mS) ---",
        f"  해석적 폐형 해: R_C = {RC_exact:.4f} ohm ({RC_exact/1e3:.4f} kOhm), R_B = {RB_exact:.4f} ohm",
        f"  최대 저주파 전압 이득 크기: |A_v| = g_m * R_C = {Av_max:.4f}",
        f"  반복 계산 수렴 과정:",
    ]
    for k, rc_k, av_k, cout_k in iter_log:
        out.append(f"    iter {k}: C_out = {cout_k*1e15:.6f} fF, R_C = {rc_k:.4f} ohm, |A_v| = {av_k:.4f}")
    out.append(f"  반복 결과: R_C = {RC_cur:.4f} ohm, R_B = {RB_iter:.4f} ohm")
    out.append(f"  상대 오차(residual): rel_err(f_pout) = {res_out:.3e}, rel_err(f_pin) = {res_in:.3e}")
    return out

def main():
    R_B, R_C, I_C, V_T, C_pi, C_mu, C_CS, f_pin, f_pout = sp.symbols(
        'R_B R_C I_C V_T C_pi C_mu C_CS f_pin f_pout', positive=True
    )
    g_m = I_C / V_T
    A_v = -g_m * R_C
    eq_out = sp.Eq(1 / (2 * sp.pi * R_C * (C_CS + (1 - 1 / A_v) * C_mu)), f_pout)
    eq_in = sp.Eq(1 / (2 * sp.pi * R_B * (C_pi + (1 - A_v) * C_mu)), f_pin)
    RC_sol = sp.simplify(sp.solve(eq_out, R_C)[0])
    RB_sol = sp.simplify(sp.solve(eq_in.subs(R_C, RC_sol), R_B)[0])

    lines = [
        "=== P5 (P11.53): 입력 극점 500 MHz · 출력 극점 2 GHz CE 단 설계 독립 검산 ===",
        "조건: Fig 11.94, I_C=1 mA, C_pi=20 fF, C_mu=5 fF, C_CS=10 fF, V_A=inf, r_pi->inf",
        f"기호 해: R_C = {RC_sol}",
        f"         R_B = {RB_sol}",
        ""
    ]
    lines.extend(solve_p5_for_vt(sp.Rational(26, 1000), "Razavi 표준 V_T = 26 mV"))
    lines.append("")
    lines.extend(solve_p5_for_vt(sp.Rational(25, 1000), "참고 V_T = 25 mV"))

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p5-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
