import sympy as sp

def main():
    A1, K, R1, R2, RD, gm1, gm3 = sp.symbols('A_1 K R_1 R_2 R_D g_m1 g_m3', positive=True)
    gmb1 = sp.Symbol('g_mb1', nonnegative=True)
    Vt = sp.Symbol('V_t')

    # Note: In Razavi Ch. 12, loop gain T = -V_return / V_test (positive for negative feedback),
    # while signed return ratio is L = V_return / V_test = -T. We compute V_return / V_test by breaking the loop with X = 0.

    # --- Circuit (a) ---
    # Cut at op amp output Y (before R1-R2 divider): X = 0 -> V_plus = 0
    Vdiv_a = (R2 / (R1 + R2)) * Vt
    Vminus_a = K * Vdiv_a
    Vret_a = A1 * (0 - Vminus_a)
    L_a = sp.simplify(Vret_a / Vt)
    T_a = sp.simplify(-L_a)
    # Cross-check by cutting at op amp (-) input:
    Vminus_a2 = Vt
    Y_a2 = A1 * (0 - Vminus_a2)
    Vret_a2 = K * (R2 / (R1 + R2)) * Y_a2
    assert sp.simplify(Vret_a2 / Vt - L_a) == 0

    # --- Circuit (b) ---
    # X = 0 -> V_minus = 0. Cut at op amp output Y (before R1-R2 divider):
    Vg3_b = (R2 / (R1 + R2)) * Vt
    # M3 CS stage with lambda=0: Vd3 = -gm3*RD*Vg3
    Vd3_b = -gm3 * RD * Vg3_b
    Vplus_b = Vd3_b
    Vret_b = A1 * (Vplus_b - 0)
    L_b = sp.simplify(Vret_b / Vt)
    T_b = sp.simplify(-L_b)
    # Cross-check by cutting at op amp (+) input:
    Vplus_b2 = Vt
    Y_b2 = A1 * (Vplus_b2 - 0)
    Vret_b2 = -gm3 * RD * (R2 / (R1 + R2)) * Y_b2
    assert sp.simplify(Vret_b2 / Vt - L_b) == 0

    # --- Circuit (c) ---
    # X = 0 -> V_minus = 0. Cut at op amp output Y (gate of M3):
    Vg3_c = Vt
    Vd3_c = -gm3 * RD * Vg3_c
    Vret_c = A1 * (Vd3_c - 0)
    L_c = sp.simplify(Vret_c / Vt)
    T_c = sp.simplify(-L_c)
    assert sp.simplify(T_b.subs(R1, 0) - T_c) == 0  # (c) is special case R1=0 of (b)

    # --- Circuit (d) ---
    # X = 0 -> V_plus = 0.
    # Cut 1: break between Y and op amp (-) input:
    Vminus_d1 = Vt
    Vg1_d1 = A1 * (0 - Vminus_d1)
    # KCL at source Y of M1 (lambda=0, general gmb1): gm1*(Vg1 - Y) - gmb1*Y = Y/R2
    Y_var = sp.Symbol('Y_var')
    kcl_Y_d1 = sp.Eq(gm1 * (Vg1_d1 - Y_var) - gmb1 * Y_var, Y_var / R2)
    Vret_d1 = sp.solve(kcl_Y_d1, Y_var)[0]
    L_d_mb = sp.simplify(Vret_d1 / Vt)
    L_d = sp.simplify(L_d_mb.subs(gmb1, 0))
    T_d = sp.simplify(-L_d)
    T_d_mb = sp.simplify(-L_d_mb)

    # Cut 2: break at gate of M1 (draws 0 current):
    kcl_Y_d2 = sp.Eq(gm1 * (Vt - Y_var) - gmb1 * Y_var, Y_var / R2)
    Y_d2 = sp.solve(kcl_Y_d2, Y_var)[0]
    Vret_d2 = A1 * (0 - Y_d2)
    assert sp.simplify(Vret_d2 / Vt - L_d_mb) == 0

    print("=== P5 (P12.04, Fig. 12.80) Independent Verification ===")
    print("Note: T = -V_return/V_test (positive loop gain for negative feedback); signed return ratio L = -T.")
    print(f"(a) T_a = {T_a}   (L_a = {L_a})")
    print(f"(b) T_b = {T_b}   (L_b = {L_b})")
    print(f"(c) T_c = {T_c}   (L_c = {L_c})")
    print(f"(d) T_d = {T_d}   (L_d = {L_d})")
    print(f"(d) with body effect g_mb1: T_d,mb = {T_d_mb}")

if __name__ == "__main__":
    main()
