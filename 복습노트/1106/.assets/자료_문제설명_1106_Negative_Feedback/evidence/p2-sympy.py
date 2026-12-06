import sympy as sp

def main():
    s = sp.Symbol('s')
    # Given numerical parameters (in SI: A, V, Ohm)
    ID1 = sp.Rational(2, 1000)       # 2 mA
    ID3 = sp.Rational(1, 1000)       # 1 mA
    WL1 = sp.Rational(200) / sp.Rational(1, 5)  # 200/0.2 = 1000
    WL2 = sp.Rational(100) / sp.Rational(1, 5)  # 100/0.2 = 500
    WL3 = sp.Rational(200) / sp.Rational(1, 5)  # 200/0.2 = 1000
    RS = sp.Integer(100)             # 100 Ohm
    RL = sp.Integer(500)             # 500 Ohm
    munCox = sp.Rational(100, 10**6) # 100 uA/V^2
    mupCox = sp.Rational(50, 10**6)  # 50 uA/V^2

    # KCL at node Y for DC bias current
    ID2 = ID1 - ID3  # 1 mA
    assert ID2 == sp.Rational(1, 1000)

    # Transconductances (square-law saturation, lambda=0)
    gm1 = sp.sqrt(2 * munCox * WL1 * ID1)
    gm2 = sp.sqrt(2 * munCox * WL2 * ID2)
    gm3 = sp.sqrt(2 * mupCox * WL3 * ID3)
    assert gm1 == sp.Rational(20, 1000)  # 20 mS
    assert gm2 == sp.Rational(10, 1000)  # 10 mS
    assert gm3 == sp.Rational(10, 1000)  # 10 mS

    # Overdrive sanity check
    Vov1 = 2 * ID1 / gm1
    Vov2 = 2 * ID2 / gm2
    Vov3 = 2 * ID3 / gm3
    assert Vov1 == sp.Rational(1, 5) and Vov2 == sp.Rational(1, 5) and Vov3 == sp.Rational(1, 5)

    # Low-frequency small-signal gain Av,XY = v_Y / v_X
    vX, vY, vOut, vIn = sp.symbols('v_X v_Y v_Out v_In')
    # KCL at Y at DC (lambda_n = lambda_p = 0, v_gs3 = 0):
    kcl_Y_dc = sp.Eq(gm1 * vX + gm2 * vY, 0)
    Av_XY = sp.simplify(sp.solve(kcl_Y_dc, vY)[0] / vX)
    assert Av_XY == -2

    # Capacitances
    C_gs1, C_gd1, C_db1 = sp.symbols('C_gs1 C_gd1 C_db1', positive=True)
    C_gs2, C_gd2, C_sb2, C_db2 = sp.symbols('C_gs2 C_gd2 C_sb2 C_db2', positive=True)
    C_gd3, C_db3 = sp.symbols('C_gd3 C_db3', positive=True)

    # Node X (Miller theorem)
    RX = RS
    CX = C_gs1 + (1 - Av_XY) * C_gd1
    assert CX == C_gs1 + 3 * C_gd1
    wp_X = sp.simplify(1 / (RX * CX))
    fp_X = sp.simplify(wp_X / (2 * sp.pi))

    # Node Y (Miller theorem)
    RY = 1 / gm2
    assert RY == 100
    CY = (1 - 1 / Av_XY) * C_gd1 + C_db1 + C_gs2 + C_sb2 + C_gd3 + C_db3
    assert sp.simplify(CY - (sp.Rational(3, 2) * C_gd1 + C_db1 + C_gs2 + C_sb2 + C_gd3 + C_db3)) == 0
    wp_Y = sp.simplify(1 / (RY * CY))
    fp_Y = sp.simplify(wp_Y / (2 * sp.pi))

    # Exact 3-node KCL verification (verify RL decouples completely when lambda=0)
    CY0 = C_db1 + C_gs2 + C_sb2 + C_gd3 + C_db3
    Cout = C_gd2 + C_db2
    eqX = sp.Eq((vX - vIn) / RS + s * C_gs1 * vX + s * C_gd1 * (vX - vY), 0)
    eqY = sp.Eq(gm1 * vX + gm2 * vY + s * C_gd1 * (vY - vX) + s * CY0 * vY, 0)
    eqOut = sp.Eq(-gm2 * vY + vOut / RL + s * Cout * vOut, 0)

    sol = sp.solve([eqX, eqY, eqOut], [vX, vY, vOut])
    H_exact = sp.simplify(sol[vOut] / vIn)
    # Check DC gain = -gm1 * RL = -0.02 * 500 = -10
    assert sp.simplify(H_exact.subs(s, 0)) == -10

    # Factor out output pole (1 + s*RL*Cout) from denominator to verify X-Y subcircuit independence from RL
    num, den = sp.fraction(sp.together(H_exact))
    den_norm = sp.expand(den / den.subs(s, 0))
    p_out_factor = 1 + s * RL * Cout
    q_XY, rem = sp.div(den_norm, p_out_factor, s)
    assert sp.simplify(rem) == 0
    poly_XY = sp.Poly(q_XY, s)
    a1_XY_exact = sp.simplify(poly_XY.coeff_monomial(s))
    tau_XY_miller = sp.simplify(1 / wp_X + 1 / wp_Y)

    print("=== P2 (2021-1_final-Q1) Independent Verification ===")
    print(f"ID2 = {ID2*1000} mA")
    print(f"gm1 = {gm1*1000} mS (1/gm1 = {1/gm1} Ohm), gm2 = {gm2*1000} mS (1/gm2 = {1/gm2} Ohm), gm3 = {gm3*1000} mS")
    print(f"Vov1 = {Vov1} V, Vov2 = {Vov2} V, |Vov3| = {Vov3} V")
    print(f"Av,XY = {Av_XY}")
    print(f"RX = {RX} Ohm, CX = {CX}")
    print(f"RY = {RY} Ohm, CY = {CY}")
    print(f"wp_X = {wp_X} [rad/s], fp_X = {fp_X} [Hz]")
    print(f"wp_Y = {wp_Y} [rad/s], fp_Y = {fp_Y} [Hz]")
    print(f"Exact DC gain = {H_exact.subs(s, 0)} (RL={RL} Ohm decouples from X and Y poles cleanly)")
    print(f"Exact (X,Y) ZVTC a1 = {a1_XY_exact}")
    print(f"Miller tau_X + tau_Y = {tau_XY_miller}")

if __name__ == "__main__":
    main()
