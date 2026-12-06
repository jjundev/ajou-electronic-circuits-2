import sympy as sp

def main():
    s = sp.Symbol('s')
    RS, RD = sp.symbols('R_S R_D', positive=True)
    gm1, gm3, gmb3 = sp.symbols('g_m1 g_m3 g_mb3', positive=True)
    ro1, ro3 = sp.symbols('r_o1 r_o3', positive=True)
    C_gs1, C_gd1, C_db1 = sp.symbols('C_gs1 C_gd1 C_db1', positive=True)
    C_gs3, C_gd3, C_sb3, C_db3 = sp.symbols('C_gs3 C_gd3 C_sb3 C_db3', positive=True)
    v_in, vX, vY, vOut = sp.symbols('v_in v_X v_Y v_Out')

    # 1. Exact DC KCL with finite r_o1, r_o3 and g_mb3 for differential half-circuit
    # M1: drain at Y, gate at X, source at AC gnd -> i_d1 = gm1*vX + vY/ro1
    # M3: drain at Out, gate at AC gnd, source at Y, body at AC gnd -> v_gs3 = -vY, v_bs3 = -vY
    #     i_d3 = -gm3*vY - gmb3*vY + (vOut - vY)/ro3
    eqY_full = sp.Eq(gm1 * vX + vY / ro1 - (-(gm3 + gmb3) * vY + (vOut - vY) / ro3), 0)
    eqOut_full = sp.Eq(-(gm3 + gmb3) * vY + (vOut - vY) / ro3 + vOut / RD, 0)
    sol_full = sp.solve([eqY_full, eqOut_full], [vY, vOut])

    # Resistance looking into source of M3 & down into drain of M3
    Av_XY_full = sp.simplify(sol_full[vY] / vX)
    Av_full = sp.simplify(sol_full[vOut] / vX)

    # High-ro limit (r_o1, r_o3 -> oo, and neglecting g_mb3 for basic approximation):
    Av_XY_approx = sp.limit(sp.limit(Av_XY_full, ro1, sp.oo), ro3, sp.oo)
    Av_approx = sp.limit(sp.limit(Av_full, ro1, sp.oo), ro3, sp.oo)
    assert sp.simplify(Av_XY_approx - (-gm1 / (gm3 + gmb3))) == 0
    assert sp.simplify(Av_approx - (-gm1 * RD)) == 0

    # Standard approximation (neglecting g_mb3 as well as r_o -> oo):
    Av_XY_std = Av_XY_approx.subs(gmb3, 0)
    assert Av_XY_std == -gm1 / gm3

    # 2. Miller's theorem poles (standard approximation: gm_eff = gm3; also keep body-effect form)
    wp_in = sp.simplify(1 / (RS * (C_gs1 + (1 - Av_XY_std) * C_gd1)))
    wp_Y = sp.simplify(gm3 / ((1 - 1 / Av_XY_std) * C_gd1 + C_db1 + C_gs3 + C_sb3))
    wp_out = sp.simplify(1 / (RD * (C_gd3 + C_db3)))

    # Body-effect included forms (gm3 -> gm3 + gmb3)
    wp_in_mb = sp.simplify(1 / (RS * (C_gs1 + (1 - Av_XY_approx) * C_gd1)))
    wp_Y_mb = sp.simplify((gm3 + gmb3) / ((1 - 1 / Av_XY_approx) * C_gd1 + C_db1 + C_gs3 + C_sb3))

    # Special case: matched M1, M3 sizes (gm1 = gm3, gmb3 = 0) -> Av_XY = -1
    wp_in_eq = sp.simplify(wp_in.subs(gm3, gm1))
    wp_Y_eq = sp.simplify(wp_Y.subs(gm3, gm1))
    assert wp_in_eq == 1 / (RS * (2 * C_gd1 + C_gs1))
    assert wp_Y_eq == gm1 / (C_db1 + 2 * C_gd1 + C_gs3 + C_sb3)

    # 3. Verify 3-node exact half-circuit KCL (with r_o -> oo, gmb3 = 0) DC gain and output pole decoupling
    CY0 = C_db1 + C_gs3 + C_sb3
    Cout = C_gd3 + C_db3
    eqX_ac = sp.Eq((vX - v_in) / RS + s * C_gs1 * vX + s * C_gd1 * (vX - vY), 0)
    eqY_ac = sp.Eq(gm1 * vX + gm3 * vY + s * C_gd1 * (vY - vX) + s * CY0 * vY, 0)
    eqOut_ac = sp.Eq(-gm3 * vY + vOut / RD + s * Cout * vOut, 0)
    sol_ac = sp.solve([eqX_ac, eqY_ac, eqOut_ac], [vX, vY, vOut])
    H_half = sp.simplify(sol_ac[vOut] / v_in)
    assert sp.simplify(H_half.subs(s, 0) - (-gm1 * RD)) == 0
    # Confirm differential gain V_out/(V_in1 - V_in2) = (2*vOut)/(2*v_in) = vOut/v_in = H_half
    num, den = sp.fraction(sp.together(H_half))
    den_norm = sp.expand(den / den.subs(s, 0))
    q_XY, rem = sp.div(den_norm, 1 + s * RD * Cout, s)
    assert sp.simplify(rem) == 0

    print("=== P3 (E11.27, Fig. 11.56(a)) Independent Verification ===")
    print(f"Differential half-circuit low-freq gain Av,XY (no body eff) = {Av_XY_std}, (with g_mb3) = {Av_XY_approx}")
    print(f"Differential low-freq gain Av0 = {Av_approx}")
    print(f"General poles (r_o -> oo, g_mb3 = 0):")
    print(f"  wp_in  = {wp_in}")
    print(f"  wp_Y   = {wp_Y}")
    print(f"  wp_out = {wp_out}")
    print(f"With body effect g_mb3 retained:")
    print(f"  wp_in  = {wp_in_mb}")
    print(f"  wp_Y   = {wp_Y_mb}")
    print(f"If gm1 = gm3 (Av,XY = -1):")
    print(f"  wp_in  = {wp_in_eq}")
    print(f"  wp_Y   = {wp_Y_eq}")
    print("Output pole (1 + s*R_D*(C_gd3 + C_db3)) factors cleanly from exact half-circuit denominator.")

if __name__ == "__main__":
    main()
