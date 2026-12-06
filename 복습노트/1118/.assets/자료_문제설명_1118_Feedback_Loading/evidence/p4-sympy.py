import sympy as sp

def solve_p4():
    gm1, gm2, RD1, RD2, RF = sp.symbols('g_m1 g_m2 R_D1 R_D2 R_F', positive=True)
    vx_in, vx_node, vout, ix = sp.symbols('v_in v_X v_out i_x')

    # 1) Exact small-signal KCL for output impedance (i_in = 0, test voltage v_out, injected current i_x)
    # Input node (i_in = 0): (v_out - v_in)/R_F - g_m1*v_in = 0
    # Node X: -g_m1*v_in + v_X/R_D1 = 0
    # Output node: g_m2*v_X + v_out/R_D2 + (v_out - v_in)/R_F = i_x
    eq1 = sp.Eq((vout - vx_in)/RF - gm1*vx_in, 0)
    eq2 = sp.Eq(-gm1*vx_in + vx_node/RD1, 0)
    eq3 = sp.Eq(gm2*vx_node + vout/RD2 + (vout - vx_in)/RF, ix)

    sol = sp.solve([eq1, eq2, eq3], [vx_in, vx_node, vout])
    Rout_exact = sp.factor(sp.simplify(sol[vout] / ix))

    # 2) Shunt-Shunt Feedback with Loading (Eq. 12.82)
    Rin_loaded = (1/gm1) * RF / (1/gm1 + RF)
    Rout_loaded = RD2 * RF / (RD2 + RF)
    R0_loaded = -gm1 * Rin_loaded * RD1 * gm2 * Rout_loaded
    K = -1 / RF
    KR0_loaded = K * R0_loaded
    Rout_cl_loaded = sp.factor(sp.simplify(Rout_loaded / (1 + KR0_loaded)))

    # 3) Large R_F approximation (R_F >> 1/g_m1, R_D2)
    Rout_open_approx = RD2
    KR0_approx = gm2 * RD1 * RD2 / RF
    Rout_cl_approx = sp.factor(sp.simplify(Rout_open_approx / (1 + KR0_approx)))

    # Check exact identity between Rout_exact and Rout_cl_loaded!
    # Wait: let's check if Rout_cl_loaded == Rout_exact identically!
    diff_loaded_vs_exact = sp.factor(sp.simplify(1/Rout_exact - 1/Rout_cl_loaded))

    # Check exact limit as R_F -> oo with T = g_m2*R_D1*R_D2/R_F held fixed
    T = sp.symbols('T', positive=True)
    ratio = sp.simplify((Rout_exact / Rout_cl_approx).subs(RD1, T*RF/(gm2*RD2)))
    limit_ratio = sp.simplify(sp.limit(ratio, RF, sp.oo))

    # Numerical sanity check: gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm
    num = {gm1: 2e-3, gm2: 2e-3, RD1: 5e3, RD2: 5e3, RF: 50e3}
    Rout_open_num = float(Rout_open_approx.subs(num))
    Rout_approx_num = float(Rout_cl_approx.subs(num))
    Rout_loaded_num = float(Rout_cl_loaded.subs(num))
    Rout_exact_num = float(Rout_exact.subs(num))

    print("P4 (E12.20) Independent SymPy Verification")
    print("=" * 60)
    print(f"Open-loop output impedance (large R_F): R_out = {Rout_open_approx}")
    print(f"Open-loop output impedance (loaded):    R_out,loaded = {sp.factor(Rout_loaded)}")
    print(f"Feedback denominator (large R_F):       1 + K*R0 = 1 + {KR0_approx}")
    print(f"Closed-loop Rout (approx, Eq. 12.82):   {Rout_cl_approx}")
    print(f"Closed-loop Rout (loaded, Y21=0):       {Rout_cl_loaded}")
    print(f"Closed-loop Rout (exact full KCL):      {Rout_exact}")
    print(f"1/Rout_exact - 1/Rout_cl_loaded =       {diff_loaded_vs_exact}")
    print(f"Limit (Rout_exact / Rout_cl_approx) as R_F -> oo (T fixed) = {limit_ratio}")
    print("\nNumerical Sanity Check (gm1=gm2=2 mS, RD1=RD2=5 kOhm, RF=50 kOhm):")
    print(f"   R_out (open-loop)  = {Rout_open_num:.4f} Ohm")
    print(f"   R_out,cl (approx)  = {Rout_approx_num:.4f} Ohm")
    print(f"   R_out,cl (loaded)  = {Rout_loaded_num:.4f} Ohm")
    print(f"   R_out,cl (exact)   = {Rout_exact_num:.4f} Ohm")

    assert limit_ratio == 1

if __name__ == "__main__":
    solve_p4()
