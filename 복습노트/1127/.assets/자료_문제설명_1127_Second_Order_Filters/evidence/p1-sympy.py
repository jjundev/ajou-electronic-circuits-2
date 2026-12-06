import sympy as sp

def main():
    s = sp.symbols('s')
    w_real = sp.symbols('omega', positive=True)
    R1, R2, C1, C2 = sp.symbols('R1 R2 C1 C2', positive=True)

    # Branch admittances and impedances for Fig. 15.17(a)
    Y1 = 1 / R1 + s * C1
    Y2 = 1 / R2 + s * C2
    Z1 = sp.simplify(1 / Y1)
    Z2 = sp.simplify(1 / Y2)

    # Derive H(s) = Vout / Vin by nodal KCL and by voltage divider
    Vin, Vout = sp.symbols('Vin Vout')
    kcl_eq = sp.Eq(Y1 * (Vin - Vout), Y2 * Vout)
    H_kcl = sp.simplify(sp.solve(kcl_eq, Vout)[0] / Vin)
    H_vdiv = sp.simplify(Z2 / (Z1 + Z2))
    assert sp.simplify(H_kcl - H_vdiv) == 0, "KCL and voltage divider disagree"

    # Canonical DC-gain / pole-zero form
    R_par = R1 * R2 / (R1 + R2)
    H_dc_expected = R2 / (R1 + R2)
    H_inf_expected = C1 / (C1 + C2)
    wz_expected = 1 / (R1 * C1)
    wp_expected = 1 / (R_par * (C1 + C2))

    H_canonical = H_dc_expected * (1 + s / wz_expected) / (1 + s / wp_expected)
    H_pz_form = H_inf_expected * (s + wz_expected) / (s + wp_expected)
    assert sp.simplify(H_kcl - H_canonical) == 0, "Canonical form mismatch"
    assert sp.simplify(H_kcl - H_pz_form) == 0, "Pole-zero form mismatch"

    # Limits and pole/zero extraction
    H_dc = sp.limit(H_kcl, s, 0)
    H_inf = sp.limit(H_kcl, s, sp.oo)
    num, den = sp.fraction(sp.together(H_kcl))
    sz = sp.solve(sp.Eq(num, 0), s)[0]
    sp_pole = sp.solve(sp.Eq(den, 0), s)[0]

    assert sp.simplify(H_dc - H_dc_expected) == 0
    assert sp.simplify(H_inf - H_inf_expected) == 0
    assert sp.simplify(sz + wz_expected) == 0
    assert sp.simplify(sp_pole + wp_expected) == 0

    # Frequency response at s = j*omega
    H_jw = sp.simplify(H_canonical.subs(s, sp.I * w_real))
    mag_sq_expected = (R2 / (R1 + R2))**2 * (1 + (w_real * R1 * C1)**2) / (1 + (w_real * R_par * (C1 + C2))**2)
    mag_sq_calc = sp.simplify(sp.re(H_jw)**2 + sp.im(H_jw)**2)
    assert sp.simplify(mag_sq_calc - mag_sq_expected) == 0

    # Pole vs zero ordering condition
    diff_wp_wz = sp.factor(wp_expected - wz_expected)

    # Numerical check across multiple frequencies
    subs_vals = {R1: 1000, R2: 2000, C1: 1e-9, C2: 2e-9}
    max_res = 0.0
    for wv in [1e2, 1e5, 1e6, 1e8]:
        h_num = complex(H_kcl.subs(subs_vals).subs(s, 1j * wv).evalf())
        h_can = complex(H_canonical.subs(subs_vals).subs(s, 1j * wv).evalf())
        res = abs(h_num - h_can)
        if res > max_res:
            max_res = res
    assert max_res < 1e-15

    print("=== P1 (E15.08 / Fig. 15.17(a) Passive RC Filter) ===")
    print(f"H(s) [rational]      = {sp.factor(H_kcl)}")
    print(f"H(s) [DC-gain form]  = (R2/(R1+R2)) * (1 + s*R1*C1) / (1 + s*(R1||R2)*(C1+C2))")
    print(f"H(s) [HF-gain form]  = (C1/(C1+C2)) * (s + 1/(R1*C1)) / (s + (R1+R2)/(R1*R2*(C1+C2)))")
    print(f"DC gain H(0)         = {sp.factor(H_dc)}")
    print(f"HF gain H(inf)       = {sp.factor(H_inf)}")
    print(f"Zero s_z             = {sz}  (omega_z = {wz_expected})")
    print(f"Pole s_p             = {sp.factor(sp_pole)}  (omega_p = {sp.factor(wp_expected)})")
    print(f"omega_p - omega_z    = {diff_wp_wz}")
    print(f"H(j*omega)           = {H_jw}")
    print(f"|H(j*omega)|^2       = {sp.factor(mag_sq_expected)}")
    print(f"Numerical check max residual = {max_res:.3e} (PASS)")

if __name__ == "__main__":
    main()
