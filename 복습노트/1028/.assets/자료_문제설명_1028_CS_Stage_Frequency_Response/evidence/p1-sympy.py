import os
import sympy as sp

def main():
    s, omega_T = sp.symbols('s omega_T', positive=True)
    j = sp.I
    g_m, C_GS, v_gs = sp.symbols('g_m C_GS v_gs', positive=True)
    mu_n, C_ox, W, L, V_ov = sp.symbols('mu_n C_ox W L V_ov', positive=True)
    # V_ov = V_GS - V_TH

    # 1. Definition of f_T: short-circuit current gain (drain shorted to AC ground, v_d = 0, v_s = 0)
    # C_GD is neglected as specified.
    # Input current at gate: i_in = s * C_GS * v_gs
    # Output current at shorted drain: i_out = g_m * v_gs (r_o and C_DB carry 0 current since v_d = 0)
    i_in = s * C_GS * v_gs
    i_out = g_m * v_gs
    beta_s = sp.simplify(i_out / i_in)

    # Magnitude at s = j * omega_T equals 1
    beta_jw = beta_s.subs(s, j * omega_T)
    mag_sq = sp.simplify(sp.Abs(beta_jw)**2)
    sol_omega_T = sp.solve(sp.Eq(mag_sq, 1), omega_T)
    omega_T_expr = sol_omega_T[0]
    f_T_expr = omega_T_expr / (2 * sp.pi)

    # 2. Saturation square-law: I_D = (1/2) * mu_n * C_ox * (W/L) * (V_GS - V_TH)^2
    V_GS, V_TH = sp.symbols('V_GS V_TH', real=True)
    I_D = sp.Rational(1, 2) * mu_n * C_ox * (W / L) * (V_GS - V_TH)**2
    g_m_derived = sp.simplify(sp.diff(I_D, V_GS))
    C_GS_expr = sp.Rational(2, 3) * W * L * C_ox

    omega_T_mos = sp.simplify(omega_T_expr.subs({g_m: g_m_derived, C_GS: C_GS_expr}))
    f_T_mos = sp.simplify(omega_T_mos / (2 * sp.pi))

    # Numerical sanity check
    subs_num = {mu_n: 0.05, L: 180e-9, V_GS: 1.0, V_TH: 0.5}  # 500 cm^2/V-s = 0.05 m^2/V-s
    num_omega = float(omega_T_mos.subs(subs_num))
    num_f = float(f_T_mos.subs(subs_num))

    lines = [
        "=== P1 (2023-1_기말-Q6): MOSFET f_T 및 omega_T 독립 검산 ===",
        "",
        "[1] f_T 정의:",
        "  드레인(출력)을 교류 접지(v_d = 0)로 단락시켰을 때, 단락 전류 이득 |i_out/i_in| = |i_d/i_g|가 1(0 dB)이 되는 주파수.",
        "",
        "[2] omega_T (g_m, C_GS 식):",
        f"  i_in(s) = {i_in}",
        f"  i_out(s) = {i_out}  (C_GD 무시, v_d=0이므로 r_o, C_DB 전류 = 0)",
        f"  beta(s) = i_out(s)/i_in(s) = {beta_s}",
        f"  |beta(j*omega_T)|^2 = {mag_sq} = 1  =>  omega_T = {omega_T_expr}",
        f"  f_T = {f_T_expr}",
        "",
        "[3] 포화 영역 및 C_GS = (2/3)*W*L*C_ox 대입:",
        f"  I_D = {I_D}",
        f"  g_m = dI_D/dV_GS = {g_m_derived}",
        f"  C_GS = {C_GS_expr}",
        f"  omega_T = {omega_T_mos}",
        f"  f_T = {f_T_mos}",
        "",
        "[4] 수치 sanity check (mu_n=0.05 m^2/V-s, L=180 nm, V_GS-V_TH=0.5 V):",
        f"  omega_T = {num_omega:.6e} rad/s, f_T = {num_f/1e9:.4f} GHz",
        f"  단위 확인: [m^2/(V*s)] * [V] / [m^2] = 1/s = rad/s (일치)"
    ]

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p1-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
