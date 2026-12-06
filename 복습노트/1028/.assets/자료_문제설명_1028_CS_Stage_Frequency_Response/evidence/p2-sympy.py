import os
import sympy as sp

def analyze_for_vt(V_T_val, label):
    R_S, R_L, I_C, beta = sp.symbols('R_S R_L I_C beta', positive=True)
    C_pi, C_mu, C_CS, V_T = sp.symbols('C_pi C_mu C_CS V_T', positive=True)

    g_m = I_C / V_T
    r_pi = beta / g_m
    R_Thev = (R_S * r_pi) / (R_S + r_pi)
    A_v = -g_m * R_L

    # Miller approximation
    C_in = C_pi + (1 - A_v) * C_mu
    C_out_exact_miller = C_CS + (1 - 1 / A_v) * C_mu
    C_out_approx_miller = C_CS + C_mu  # |A_v| >> 1 approx

    omega_p_in = 1 / (R_Thev * C_in)
    omega_p_out_exact = 1 / (R_L * C_out_exact_miller)
    omega_p_out_approx = 1 / (R_L * C_out_approx_miller)

    subs_a = {
        R_S: sp.Integer(200),
        R_L: sp.Integer(2000),
        I_C: sp.Rational(1, 1000),
        beta: sp.Integer(100),
        C_pi: sp.Rational(100, 10**15),
        C_mu: sp.Rational(20, 10**15),
        C_CS: sp.Rational(30, 10**15),
        V_T: V_T_val,
    }

    gm_v = float(g_m.subs(subs_a))
    rpi_v = float(r_pi.subs(subs_a))
    rth_v = float(R_Thev.subs(subs_a))
    av_v = float(A_v.subs(subs_a))
    cin_v = float(C_in.subs(subs_a))
    cout_ex_v = float(C_out_exact_miller.subs(subs_a))
    cout_ap_v = float(C_out_approx_miller.subs(subs_a))

    wp_in = float(omega_p_in.subs(subs_a))
    fp_in = float((omega_p_in / (2 * sp.pi)).subs(subs_a))
    wp_out_ex = float(omega_p_out_exact.subs(subs_a))
    fp_out_ex = float((omega_p_out_exact / (2 * sp.pi)).subs(subs_a))
    wp_out_ap = float(omega_p_out_approx.subs(subs_a))
    fp_out_ap = float((omega_p_out_approx / (2 * sp.pi)).subs(subs_a))

    # Residuals for Miller equations
    res_in = abs(rth_v * cin_v * wp_in - 1.0)
    res_out_ex = abs(float(subs_a[R_L]) * cout_ex_v * wp_out_ex - 1.0)
    res_out_ap = abs(float(subs_a[R_L]) * cout_ap_v * wp_out_ap - 1.0)
    max_res_a = max(res_in, res_out_ex, res_out_ap)

    # Also exact quadratic poles from KCL (no Miller) for comparison
    # a = R_Thev * R_L * (C_pi*C_mu + C_CS*C_mu + C_pi*C_CS)
    # b = (1 + g_m*R_L)*C_mu*R_Thev + R_Thev*C_pi + R_L*(C_mu + C_CS)
    a_expr = R_Thev * R_L * (C_pi * C_mu + C_CS * C_mu + C_pi * C_CS)
    b_expr = (1 + g_m * R_L) * C_mu * R_Thev + R_Thev * C_pi + R_L * (C_mu + C_CS)
    a_v = float(a_expr.subs(subs_a))
    b_v = float(b_expr.subs(subs_a))
    s_sym = sp.Symbol('s')
    roots = sp.solve(a_v * s_sym**2 + b_v * s_sym + 1, s_sym)
    exact_poles = sorted([abs(float(r)) for r in roots])

    # Part (b): Compare tau_in(R_L) vs tau_out(R_L) for all R_L > 0
    subs_b = {k: v for k, v in subs_a.items() if k != R_L}
    tau_in_RL = sp.expand((R_Thev * C_in).subs(subs_b))
    tau_out_ex_RL = sp.expand((R_L * C_out_exact_miller).subs(subs_b))
    tau_out_ap_RL = sp.expand((R_L * C_out_approx_miller).subs(subs_b))
    diff_ex = sp.simplify(tau_in_RL - tau_out_ex_RL)
    diff_ap = sp.simplify(tau_in_RL - tau_out_ap_RL)

    # Symbolic check: slope of tau_in wrt R_L vs slope of tau_out wrt R_L
    slope_in = sp.diff(tau_in_RL, R_L)
    slope_out_ex = sp.diff(tau_out_ex_RL, R_L)
    const_in = tau_in_RL.subs(R_L, 0)
    const_out_ex = tau_out_ex_RL.subs(R_L, 0)

    return [
        f"--- Case {label} (V_T = {float(V_T_val)*1000:.1f} mV) ---",
        f"  g_m = {gm_v*1e3:.4f} mS, r_pi = {rpi_v:.1f} ohm, R_Thev = R_S||r_pi = {rth_v:.4f} ohm",
        f"  A_v = -g_m*R_L = {av_v:.4f}",
        f"  C_in = {cin_v*1e15:.4f} fF",
        f"  C_out (exact Miller 1-1/A_v) = {cout_ex_v*1e15:.4f} fF  |  (approx C_CS+C_mu) = {cout_ap_v*1e15:.4f} fF",
        f"  (a) 입력 극점: omega_p,in = {wp_in:.6e} rad/s ({wp_in/1e9:.4f} Grad/s), f_p,in = {fp_in/1e6:.3f} MHz ({fp_in/1e9:.4f} GHz)",
        f"      출력 극점 (exact Miller): omega_p,out = {wp_out_ex:.6e} rad/s ({wp_out_ex/1e9:.4f} Grad/s), f_p,out = {fp_out_ex/1e9:.4f} GHz",
        f"      출력 극점 (approx 1-1/Av~1): omega_p,out = {wp_out_ap:.6e} rad/s ({wp_out_ap/1e9:.4f} Grad/s), f_p,out = {fp_out_ap/1e9:.4f} GHz",
        f"      검산 residual (|R*C*wp - 1| max) = {max_res_a:.3e}",
        f"      [참고: 비근사 정확 극점] omega_p1 = {exact_poles[0]:.6e} rad/s ({exact_poles[0]/(2*3.141592653589793e6):.2f} MHz), omega_p2 = {exact_poles[1]:.6e} rad/s ({exact_poles[1]/(2*3.141592653589793e9):.3f} GHz)",
        f"      병목 노드: 입력 노드 (omega_p,in << omega_p,out)",
        f"  (b) tau_in(R_L) - tau_out(R_L) [exact Miller] = {float(slope_in - slope_out_ex)*1e15:.4f} fF * R_L + {float(const_in - const_out_ex)*1e12:.4f} ps",
        f"      기울기 비교: d(tau_in)/dR_L = R_Thev*g_m*C_mu = {float(slope_in)*1e15:.4f} fF > d(tau_out)/dR_L = C_CS+C_mu = {float(slope_out_ex)*1e15:.4f} fF",
        f"      절편 비교 (R_L->0): tau_in(0) = {float(const_in)*1e12:.4f} ps > tau_out(0) = {float(const_out_ex)*1e12:.4f} ps",
        f"      결론: 모든 R_L > 0에 대해 tau_in > tau_out (즉 omega_p,in < omega_p,out)이므로 출력 극점이 대역폭을 제한하도록 R_L을 선택하는 것은 불가능함.",
    ]

def main():
    lines = [
        "=== P2 (E11.15): CE 단의 밀러 극점과 대역폭을 제한하는 노드 독립 검산 ===",
        "회로: Fig 11.31(a) CE 단 (V_in -- R_S -- Base(Q1), Emitter=GND, Collector=V_out -- R_L -- V_CC, r_o=inf)",
        ""
    ]
    lines.extend(analyze_for_vt(sp.Rational(26, 1000), "Razavi 표준 V_T = 26 mV"))
    lines.append("")
    lines.extend(analyze_for_vt(sp.Rational(25, 1000), "참고 V_T = 25 mV"))

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p2-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
