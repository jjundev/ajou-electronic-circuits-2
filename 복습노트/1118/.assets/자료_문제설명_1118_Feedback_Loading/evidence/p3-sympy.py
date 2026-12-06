import sympy as sp

def solve_p3():
    gm1, gm2, RD1, RD2, RF = sp.symbols('g_m1 g_m2 R_D1 R_D2 R_F', positive=True)
    iin, vin, vx, vout = sp.symbols('i_in v_in v_X v_out')

    # 1) Exact small-signal KCL (lambda = 0)
    eq1 = sp.Eq(iin + (vout - vin)/RF - gm1*vin, 0)
    eq2 = sp.Eq(-gm1*vin + vx/RD1, 0)
    eq3 = sp.Eq(gm2*vx + vout/RD2 + (vout - vin)/RF, 0)

    sol = sp.solve([eq1, eq2, eq3], [vin, vx, vout])
    Rin_exact = sp.factor(sp.simplify(sol[vin] / iin))

    # 2) Shunt-Shunt Feedback with Loading (Eq. 12.78)
    Rin_loaded = (1/gm1) * RF / (1/gm1 + RF)
    Rout_loaded = RD2 * RF / (RD2 + RF)
    R0_loaded = -gm1 * Rin_loaded * RD1 * gm2 * Rout_loaded
    K = -1 / RF
    KR0_loaded = K * R0_loaded
    Rin_cl_loaded = sp.factor(sp.simplify(Rin_loaded / (1 + KR0_loaded)))

    # 3) Large R_F approximation (R_F >> 1/g_m1, R_D2)
    Rin_open_approx = 1 / gm1
    KR0_approx = gm2 * RD1 * RD2 / RF
    Rin_cl_approx = sp.factor(sp.simplify(Rin_open_approx / (1 + KR0_approx)))

    # Check exact limit as R_F -> oo with T = g_m2*R_D1*R_D2/R_F held fixed
    T = sp.symbols('T', positive=True)
    ratio = sp.simplify((Rin_exact / Rin_cl_approx).subs(RD1, T*RF/(gm2*RD2)))
    limit_ratio = sp.simplify(sp.limit(ratio, RF, sp.oo))

    # Check difference between Rin_exact and Rin_cl_loaded (due to Y21 forward feedthrough 1/RF)
    diff_loaded_vs_exact = sp.factor(sp.simplify(1/Rin_exact - 1/Rin_cl_loaded))

    # Numerical sanity check: gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm
    num = {gm1: 2e-3, gm2: 2e-3, RD1: 5e3, RD2: 5e3, RF: 50e3}
    Rin_open_num = float(Rin_open_approx.subs(num))
    Rin_approx_num = float(Rin_cl_approx.subs(num))
    Rin_loaded_num = float(Rin_cl_loaded.subs(num))
    Rin_exact_num = float(Rin_exact.subs(num))

    print("P3 (E12.19) Independent SymPy Verification")
    print("=" * 60)
    print(f"Open-loop input impedance (large R_F): R_in = {Rin_open_approx}")
    print(f"Open-loop input impedance (loaded):    R_in,loaded = {sp.factor(Rin_loaded)}")
    print(f"Feedback denominator (large R_F):      1 + K*R0 = 1 + {KR0_approx}")
    print(f"Closed-loop Rin (approx, Eq. 12.78):   {Rin_cl_approx}")
    print(f"Closed-loop Rin (loaded, Y21=0):       {Rin_cl_loaded}")
    print(f"Closed-loop Rin (exact full KCL):      {Rin_exact}")
    print(f"1/Rin_exact - 1/Rin_cl_loaded =        {diff_loaded_vs_exact}")
    print(f"Limit (Rin_exact / Rin_cl_approx) as R_F -> oo (T fixed) = {limit_ratio}")
    print("\nNumerical Sanity Check (gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm):")
    print(f"   R_in (open-loop)   = {Rin_open_num:.4f} Ohm")
    print(f"   R_in,cl (approx)   = {Rin_approx_num:.4f} Ohm")
    print(f"   R_in,cl (loaded)   = {Rin_loaded_num:.4f} Ohm")
    print(f"   R_in,cl (exact)    = {Rin_exact_num:.4f} Ohm")

    assert limit_ratio == 1

if __name__ == "__main__":
    solve_p3()
