import sympy as sp

def main():
    s = sp.symbols('s')
    w_real = sp.symbols('omega', positive=True)
    R1, R2, C1, C2 = sp.symbols('R1 R2 C1 C2', positive=True)
    A0 = sp.symbols('A0', positive=True)

    # Input branch: R1 || C1, Feedback branch: R2 || C2
    Y1 = 1 / R1 + s * C1
    Y2 = 1 / R2 + s * C2
    Z1 = sp.simplify(1 / Y1)
    Z2 = sp.simplify(1 / Y2)

    # 1) Finite open-loop gain A0: Vout = -A0 * Vx, KCL at Vx
    Vin, Vout = sp.symbols('Vin Vout')
    Vx = -Vout / A0
    kcl_finite = sp.Eq(Y1 * (Vin - Vx) + Y2 * (Vout - Vx), 0)
    H_finite = sp.simplify(sp.solve(kcl_finite, Vout)[0] / Vin)

    # Ideal op-amp limit (A0 -> oo)
    H_ideal_limit = sp.simplify(sp.limit(H_finite, A0, sp.oo))
    H_ideal_z = sp.simplify(-Z2 / Z1)
    H_ideal_y = sp.simplify(-Y1 / Y2)
    assert sp.simplify(H_ideal_limit - H_ideal_z) == 0
    assert sp.simplify(H_ideal_limit - H_ideal_y) == 0

    # Canonical forms for ideal op-amp
    H_dc_expected = -R2 / R1
    H_inf_expected = -C1 / C2
    wz_expected = 1 / (R1 * C1)
    wp_expected = 1 / (R2 * C2)

    H_canonical = H_dc_expected * (1 + s / wz_expected) / (1 + s / wp_expected)
    H_pz_form = H_inf_expected * (s + wz_expected) / (s + wp_expected)
    assert sp.simplify(H_ideal_limit - H_canonical) == 0
    assert sp.simplify(H_ideal_limit - H_pz_form) == 0

    # DC/HF gains and pole/zero
    H_dc = sp.limit(H_ideal_limit, s, 0)
    H_inf = sp.limit(H_ideal_limit, s, sp.oo)
    num, den = sp.fraction(sp.together(H_ideal_limit))
    sz = sp.solve(sp.Eq(num, 0), s)[0]
    sp_pole = sp.solve(sp.Eq(den, 0), s)[0]

    assert sp.simplify(H_dc - H_dc_expected) == 0
    assert sp.simplify(H_inf - H_inf_expected) == 0
    assert sp.simplify(sz + wz_expected) == 0
    assert sp.simplify(sp_pole + wp_expected) == 0

    # Frequency response at s = j*omega
    H_jw = sp.simplify(H_canonical.subs(s, sp.I * w_real))
    mag_sq_expected = (R2 / R1)**2 * (1 + (w_real * R1 * C1)**2) / (1 + (w_real * R2 * C2)**2)
    mag_sq_calc = sp.simplify(sp.re(H_jw)**2 + sp.im(H_jw)**2)
    assert sp.simplify(mag_sq_calc - mag_sq_expected) == 0

    # Check finite-A0 zero and DC gain
    num_fin, den_fin = sp.fraction(sp.together(H_finite))
    sz_fin = sp.solve(sp.Eq(num_fin, 0), s)[0]
    sp_fin = sp.solve(sp.Eq(den_fin, 0), s)[0]
    assert sp.simplify(sz_fin + wz_expected) == 0

    # Numerical check
    subs_vals = {R1: 1000, R2: 5000, C1: 2e-9, C2: 1e-9}
    max_res = 0.0
    for wv in [1e2, 1e5, 1e6, 1e8]:
        h_fin = complex(H_finite.subs(subs_vals).subs({A0: 1e9, s: 1j * wv}).evalf())
        h_id = complex(H_canonical.subs(subs_vals).subs(s, 1j * wv).evalf())
        res = abs(h_fin - h_id)
        if res > max_res:
            max_res = res
    assert max_res < 1e-6

    print("=== P2 (E15.09 / Fig. 15.18(a) Active Inverting RC Filter) ===")
    print(f"H_finite(s)          = {sp.factor(H_finite)}")
    print(f"H_ideal(s) [A0->inf] = {sp.factor(H_ideal_limit)}")
    print(f"H_ideal(s) [canon]   = -(R2/R1) * (1 + s*R1*C1) / (1 + s*R2*C2)")
    print(f"H_ideal(s) [pz]      = -(C1/C2) * (s + 1/(R1*C1)) / (s + 1/(R2*C2))")
    print(f"DC gain H(0)         = {H_dc}")
    print(f"HF gain H(inf)       = {H_inf}")
    print(f"Zero s_z             = {sz}  (omega_z = {wz_expected})")
    print(f"Pole s_p             = {sp_pole}  (omega_p = {wp_expected})")
    print(f"Finite-A0 zero       = {sz_fin} (unchanged)")
    print(f"Finite-A0 pole       = {sp.factor(sp_fin)}")
    H_jw_canon = -(R2 / R1) * (1 + sp.I * w_real * R1 * C1) / (1 + sp.I * w_real * R2 * C2)
    assert sp.simplify(H_jw - H_jw_canon) == 0
    print(f"H_ideal(j*omega)     = -(R2/R1) * (1 + j*omega*R1*C1) / (1 + j*omega*R2*C2) [verified == {H_jw}]")
    print(f"|H_ideal(j*omega)|^2 = {sp.factor(mag_sq_expected)}")
    print(f"Numerical check (A0=1e9 vs ideal) max residual = {max_res:.3e} (PASS)")

if __name__ == "__main__":
    main()
