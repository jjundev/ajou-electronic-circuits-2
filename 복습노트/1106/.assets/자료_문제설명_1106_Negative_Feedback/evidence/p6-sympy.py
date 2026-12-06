import sympy as sp

def main():
    A1, K, R1, R2, RD, gm1, gm3 = sp.symbols('A_1 K R_1 R_2 R_D g_m1 g_m3', positive=True)
    gmb1 = sp.Symbol('g_mb1', nonnegative=True)
    X, Y = sp.symbols('X Y')

    # Loop gains from P12.04 (positive negative-feedback convention T = -V_ret/V_t)
    T_a = A1 * K * R2 / (R1 + R2)
    T_b = A1 * gm3 * RD * R2 / (R1 + R2)
    T_c = A1 * gm3 * RD
    T_d = A1 * gm1 * R2 / (1 + gm1 * R2)
    T_d_mb = A1 * gm1 * R2 / (1 + (gm1 + gmb1) * R2)

    # Forward gains A_fwd (from X to Y with feedback broken)
    Afwd_a = A1
    Afwd_b = -A1
    Afwd_c = -A1
    Afwd_d = A1 * gm1 * R2 / (1 + gm1 * R2)
    Afwd_d_mb = A1 * gm1 * R2 / (1 + (gm1 + gmb1) * R2)

    # Closed-loop gains via feedback formula A_CL = A_fwd / (1 + T)
    ACL_a_fb = sp.simplify(Afwd_a / (1 + T_a))
    ACL_b_fb = sp.simplify(Afwd_b / (1 + T_b))
    ACL_c_fb = sp.simplify(Afwd_c / (1 + T_c))
    ACL_d_fb = sp.simplify(Afwd_d / (1 + T_d))
    ACL_d_mb_fb = sp.simplify(Afwd_d_mb / (1 + T_d_mb))

    # Direct circuit node equations (independent check without feedback formula)
    # (a): Y = A1 * (X - K*(R2/(R1+R2))*Y)
    eq_a = sp.Eq(Y, A1 * (X - K * (R2 / (R1 + R2)) * Y))
    ACL_a_direct = sp.simplify(sp.solve(eq_a, Y)[0] / X)
    assert sp.simplify(ACL_a_fb - ACL_a_direct) == 0

    # (b): Vg3 = (R2/(R1+R2))*Y, V+ = -gm3*RD*Vg3, V- = X, Y = A1*(V+ - V-)
    eq_b = sp.Eq(Y, A1 * (-gm3 * RD * (R2 / (R1 + R2)) * Y - X))
    ACL_b_direct = sp.simplify(sp.solve(eq_b, Y)[0] / X)
    assert sp.simplify(ACL_b_fb - ACL_b_direct) == 0

    # (c): Vg3 = Y, V+ = -gm3*RD*Y, V- = X, Y = A1*(V+ - V-)
    eq_c = sp.Eq(Y, A1 * (-gm3 * RD * Y - X))
    ACL_c_direct = sp.simplify(sp.solve(eq_c, Y)[0] / X)
    assert sp.simplify(ACL_c_fb - ACL_c_direct) == 0

    # (d): Vg1 = A1*(X - Y), KCL at Y: gm1*(Vg1 - Y) - gmb1*Y = Y/R2
    Vg1 = A1 * (X - Y)
    eq_d = sp.Eq(gm1 * (Vg1 - Y) - gmb1 * Y, Y / R2)
    ACL_d_mb_direct = sp.simplify(sp.solve(eq_d, Y)[0] / X)
    ACL_d_direct = sp.simplify(ACL_d_mb_direct.subs(gmb1, 0))
    assert sp.simplify(ACL_d_fb - ACL_d_direct) == 0
    assert sp.simplify(ACL_d_mb_fb - ACL_d_mb_direct) == 0

    # Ideal op-amp limits (A1 -> oo)
    lim_a = sp.limit(ACL_a_direct, A1, sp.oo)
    lim_b = sp.limit(ACL_b_direct, A1, sp.oo)
    lim_c = sp.limit(ACL_c_direct, A1, sp.oo)
    lim_d = sp.limit(ACL_d_direct, A1, sp.oo)
    assert sp.simplify(lim_a - (R1 + R2) / (K * R2)) == 0
    assert sp.simplify(lim_b - (-(R1 + R2) / (gm3 * RD * R2))) == 0
    assert sp.simplify(lim_c - (-1 / (gm3 * RD))) == 0
    assert lim_d == 1

    print("=== P6 (P12.05, Fig. 12.80) Independent Verification ===")
    print(f"(a) Y/X = {ACL_a_fb}   | A1->oo: {lim_a}")
    print(f"(b) Y/X = {ACL_b_fb}   | A1->oo: {lim_b}")
    print(f"(c) Y/X = {ACL_c_fb}   | A1->oo: {lim_c}")
    print(f"(d) Y/X = {ACL_d_fb}   | A1->oo: {lim_d}")
    print(f"(d) with body effect g_mb1: Y/X = {ACL_d_mb_fb}")
    print("All feedback-formula gains match direct KCL solutions identically.")

if __name__ == "__main__":
    main()
