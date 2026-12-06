import sympy as sp

def main():
    # Symbols
    s = sp.Symbol('s')
    IC1, VT = sp.symbols('I_C1 V_T', positive=True)
    RB, RC, r_pi1 = sp.symbols('R_B R_C r_pi1', positive=True)
    C_pi1, C_mu1, C_CS1 = sp.symbols('C_pi1 C_mu1 C_CS1', positive=True)
    C_pi2, C_mu2, C_CS2 = sp.symbols('C_pi2 C_mu2 C_CS2', positive=True)
    C_mu3, C_CS3 = sp.symbols('C_mu3 C_CS3', positive=True)
    v_in = sp.Symbol('v_in')

    # 1. DC Bias Currents & Transconductances
    IC3 = sp.Rational(3, 4) * IC1
    IC2 = IC1 - IC3  # Q3 provides 75% of Q1 bias current -> Q2 carries 25%
    gm1 = IC1 / VT
    gm2 = IC2 / VT
    gm_ratio = sp.simplify(gm2 / gm1)
    assert gm_ratio == sp.Rational(1, 4)

    # Use symbolic gm1 with gm2 = gm1/4
    gm1_sym = sp.Symbol('g_m1', positive=True)
    gm2_sym = gm1_sym / 4

    # 2. Low-frequency voltage gain A_v,XY from X (base of Q1) to Y (collector of Q1 / emitter of Q2)
    # Solve DC/low-freq KCL at node Y with V_A = inf (r_o1 = r_o2 = r_o3 = inf, g_m3*v_eb3 = 0):
    vX, vY, vOut = sp.symbols('v_X v_Y v_Out')
    # At node Y: gm1*vX + (-gm2)*(-vY) = 0 -> wait: current leaving Y into emitter of Q2 is gm2 * vY (since v_pi2 = -vY)
    # KCL at Y (sum of currents leaving Y): gm1*vX + gm2*vY = 0
    kcl_Y_dc = sp.Eq(gm1_sym * vX + gm2_sym * vY, 0)
    vY_dc = sp.solve(kcl_Y_dc, vY)[0]
    Av_XY = sp.simplify(vY_dc / vX)
    assert Av_XY == -4

    # Standard cascode Fig. 11.50(a) comparison: IC2 = IC1 -> gm2 = gm1 -> Av_XY_std = -1
    Av_XY_std = -gm1_sym / gm1_sym
    miller_X_factor = sp.simplify(1 - Av_XY)
    miller_Y_factor = sp.simplify(1 - 1 / Av_XY)
    miller_X_std = sp.simplify(1 - Av_XY_std)
    assert miller_X_factor == 5
    assert miller_Y_factor == sp.Rational(5, 4)
    assert miller_X_std == 2

    # 3. Node resistances & Miller-split capacitances -> 3 Poles
    RX = (RB * r_pi1) / (RB + r_pi1)
    CX = C_pi1 + miller_X_factor * C_mu1
    wp_in = sp.simplify(1 / (RX * CX))

    RY = 1 / gm2_sym  # = 4 / gm1
    CY = miller_Y_factor * C_mu1 + C_CS1 + C_pi2 + C_mu3 + C_CS3
    wp_Y = sp.simplify(1 / (RY * CY))

    Rout = RC
    Cout = C_mu2 + C_CS2
    wp_out = sp.simplify(1 / (Rout * Cout))

    # 4. Cross-check against exact 3-node small-signal KCL (without Miller approximation)
    CY0 = C_CS1 + C_pi2 + C_mu3 + C_CS3
    # Node X (base of Q1):
    eqX = sp.Eq((vX - v_in) / RB + vX / r_pi1 + s * C_pi1 * vX + s * C_mu1 * (vX - vY), 0)
    # Node Y (C1 / E2 / C3):
    eqY = sp.Eq(gm1_sym * vX + gm2_sym * vY + s * C_mu1 * (vY - vX) + s * CY0 * vY, 0)
    # Node Out (C2):
    eqOut = sp.Eq(-gm2_sym * vY + vOut / RC + s * Cout * vOut, 0)

    sol = sp.solve([eqX, eqY, eqOut], [vX, vY, vOut])
    H_exact = sp.simplify(sol[vOut] / v_in)
    H_dc = sp.simplify(H_exact.subs(s, 0))
    expected_H_dc = sp.simplify(-(r_pi1 / (RB + r_pi1)) * gm1_sym * RC)
    assert sp.simplify(H_dc - expected_H_dc) == 0

    # Check zero-value time constant sum vs Miller time constants
    num, den = sp.fraction(sp.together(H_exact))
    den_poly = sp.Poly(sp.expand(den / den.subs(s, 0)), s)
    a1_exact = sp.simplify(den_poly.coeff_monomial(s))
    # Miller time constant sum: 1/wp_in + 1/wp_Y + 1/wp_out
    tau_miller_sum = sp.simplify(1 / wp_in + 1 / wp_Y + 1 / wp_out)
    diff_tau = sp.simplify(tau_miller_sum - a1_exact)
    # Exact ZVTC for C_mu1 is RX + RY*(1 + gm1*RX), whereas Miller gives RX*(1+4) + RY*(1+1/4)
    # Difference should strictly be (1/4)*RY = 1/gm1 * C_mu1? Let's verify:
    # Miller C_mu1 coeff: 5*RX + (5/4)*RY = 5*RX + 5/gm1
    # Exact C_mu1 coeff: RX + RY*(1 + gm1*RX) = RX + 4/gm1 + 4*RX = 5*RX + 4/gm1
    # Difference = 1/gm1 * C_mu1!
    assert sp.simplify(diff_tau - C_mu1 / gm1_sym) == 0

    print("=== P1 (P11.49) Independent Verification ===")
    print(f"IC2/IC1 = {sp.simplify(IC2 / IC1)}")
    print(f"gm2/gm1 = {gm_ratio}")
    print(f"Av,XY = {Av_XY} (standard cascode Fig. 11.50(a): {Av_XY_std})")
    print(f"Miller input factor (1 - Av,XY) = {miller_X_factor} (vs standard: {miller_X_std})")
    print(f"Miller Y factor (1 - 1/Av,XY) = {miller_Y_factor}")
    print(f"wp_in  = {wp_in}")
    print(f"wp_Y   = {wp_Y}")
    print(f"wp_out = {wp_out}")
    print(f"Exact DC gain Vout/Vin(0) = {H_dc}")
    print(f"Exact ZVTC a1 = {sp.factor(a1_exact)}")
    print(f"Miller tau_sum - a1_exact = {diff_tau} (purely C_mu1/gm1 double-counting of C_mu1 at Y)")
    print("Miller effect comparison: MORE significant than standard cascode (5*C_mu1 vs 2*C_mu1, 2.5x larger).")

if __name__ == "__main__":
    main()
