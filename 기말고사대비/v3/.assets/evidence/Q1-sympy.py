#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q1 (X11.20 CG + P11.42 Active Inductor)."""

import math
import sympy as sp


def par(a, b):
    return (a * b) / (a + b)


def main():
    print("=== Q1(1): CG Stage (X11.20 = E11.20 + CL=150 fF) ===")
    RS_v = 200.0
    RD_v = 2000.0
    gm_v = 1.0 / 150.0
    CGS_v = 250e-15
    CGD_v = 80e-15
    CDB_v = 100e-15
    CSB_v = 100e-15
    CL_v = 150e-15

    # Exact KCL verification for CG stage
    s, RS, RD, gm, CGS, CGD, CDB, CSB, CL, Vin = sp.symbols(
        "s R_S R_D g_m C_GS C_GD C_DB C_SB C_L V_in", positive=True
    )
    VX, VY = sp.symbols("V_X V_Y")
    # Gate is AC ground => v_gs = -V_X, i_d = g_m * (-V_X) flowing drain -> source
    # Node X (source): (V_X - V_in)/R_S + V_X*s*(C_GS + C_SB) - g_m*(-V_X) = 0
    eqX = sp.Eq((VX - Vin) / RS + VX * s * (CGS + CSB) + gm * VX, 0)
    # Node Y (drain): V_Y/R_D + V_Y*s*(C_GD + C_DB + C_L) + g_m*(-V_X) = 0
    eqY = sp.Eq(VY / RD + VY * s * (CGD + CDB + CL) - gm * VX, 0)
    sol = sp.solve([eqX, eqY], [VX, VY])
    H = sp.simplify(sol[VY] / Vin)

    A0_sym = sp.simplify(H.subs(s, 0))
    A0_expected = gm * RD / (1 + gm * RS)
    assert sp.simplify(A0_sym - A0_expected) == 0, f"A0 mismatch: {A0_sym}"

    RX_sym = par(RS, 1 / gm)
    CX_sym = CGS + CSB
    RY_sym = RD
    CY_sym = CGD + CDB + CL
    H_expected = A0_expected / ((1 + s * RX_sym * CX_sym) * (1 + s * RY_sym * CY_sym))
    assert sp.simplify(H - H_expected) == 0, "CG H(s) exact factored form mismatch"
    print(f"Exact CG H(s) verified: A0 = {A0_sym}, exact 2-pole decoupling (no Miller, no zero)")

    # Numerical values
    A0_num = gm_v * RD_v / (1.0 + gm_v * RS_v)
    A0_dB = 20.0 * math.log10(A0_num)
    RX_num = (RS_v * (1.0 / gm_v)) / (RS_v + 1.0 / gm_v)
    CX_num = CGS_v + CSB_v
    wpX = 1.0 / (RX_num * CX_num)
    fpX = wpX / (2.0 * math.pi)

    CY_num = CGD_v + CDB_v + CL_v
    wpY = 1.0 / (RD_v * CY_num)
    fpY = wpY / (2.0 * math.pi)

    CY_noCL = CGD_v + CDB_v
    fpY_noCL = 1.0 / (2.0 * math.pi * RD_v * CY_noCL)

    # Exact -3 dB frequency of H(j*w) with two real poles
    # (1 + (f/fpX)^2)*(1 + (f/fpY)^2) = 2
    u = sp.Symbol("u", positive=True)
    f3dB_sol = sp.nsolve((1 + u / fpX**2) * (1 + u / fpY**2) - 2, fpY**2)
    f3dB = math.sqrt(float(f3dB_sol))

    # CS E11.18 reference (CL=0)
    fp1_CS = 263.4e6  # from v2 E11.18 exact
    print(f"A0 = 40/7 = {A0_num:.4f} V/V ({A0_dB:.2f} dB)")
    print(f"R_X = 600/7 = {RX_num:.4f} Ohm, C_X = {CX_num*1e15:.1f} fF")
    print(f"f_p,X = {fpX/1e9:.4f} GHz ({fpX/1e6:.2f} MHz)")
    print(f"R_Y = {RD_v:.1f} Ohm, C_Y(with CL=150fF) = {CY_num*1e15:.1f} fF")
    print(f"f_p,Y(CL=150fF) = {fpY/1e6:.2f} MHz")
    print(f"f_p,Y(CL=0, E11.20) = {fpY_noCL/1e6:.2f} MHz")
    print(f"Exact f_-3dB(CL=150fF) = {f3dB/1e6:.2f} MHz (fpX/fpY = {fpX/fpY:.2f})")
    print(f"Comparison vs CS(E11.18, CL=0) f_p1={fp1_CS/1e6:.1f} MHz: CG(CL=0) is {fpY_noCL/fp1_CS:.2f}x wider")

    print("\n=== Q1(2): Active Inductor (P11.42, Fig 11.84) ===")
    R1, C1, gm1 = sp.symbols("R_1 C_1 g_m1", positive=True)
    Vx, Vg = sp.symbols("V_x V_g")
    # KCL at gate node V_g: (V_g - V_x)/R_1 + s*C_1*V_g = 0
    eq_g = sp.Eq((Vg - Vx) / R1 + s * C1 * Vg, 0)
    Vg_sol = sp.solve(eq_g, Vg)[0]
    # Test current I_x = (V_x - V_g)/R_1 + g_m1*V_g
    Ix = sp.simplify((Vx - Vg_sol) / R1 + gm1 * Vg_sol)
    Zin = sp.simplify(Vx / Ix)
    Zin_expected = (1 + s * R1 * C1) / (gm1 + s * C1)
    assert sp.simplify(Zin - Zin_expected) == 0, f"Zin mismatch: {Zin}"

    Zin_0 = sp.simplify(Zin.subs(s, 0))
    Zin_inf = sp.limit(Zin, s, sp.oo)
    wz = 1 / (R1 * C1)
    wp = gm1 / C1
    assert Zin_0 == 1 / gm1
    assert Zin_inf == R1
    # Check phase > 0 (inductive) iff wp > wz <=> gm1*R1 > 1 <=> R1 > 1/gm1
    w = sp.Symbol("w", positive=True)
    Zjw = sp.simplify(Zin.subs(s, sp.I * w))
    im_Z = sp.simplify(sp.im(Zjw))
    # Im(Z) = w*C1*(gm1*R1 - 1) / (gm1^2 + w^2*C1^2)
    im_expected = w * C1 * (gm1 * R1 - 1) / (gm1**2 + w**2 * C1**2)
    assert sp.simplify(im_Z - im_expected) == 0, f"Im(Z) mismatch: {im_Z}"

    # Equivalent series inductance in inductive region (w << wp, R1 >> 1/gm1):
    # Z(s) ~ (1/gm1) + s*(R1*C1/gm1) when s*C1 << gm1
    # Exact series expansion around s=0:
    Z_ser = sp.series(Zin, s, 0, 2).removeO()
    Leq_low = sp.simplify(sp.diff(Z_ser, s).subs(s, 0))
    Leq_expected = (R1 - 1 / gm1) * C1 / gm1
    assert sp.simplify(Leq_low - Leq_expected) == 0, f"Leq mismatch: {Leq_low}"

    print(f"Z_in(s) = {Zin}")
    print(f"Z_in(0) = {Zin_0}, Z_in(inf) = {Zin_inf}")
    print(f"omega_z = {wz}, omega_p = {wp}")
    print(f"Im(Z_in(jw)) = {im_Z}  (> 0 iff R_1 > 1/g_m1)")
    print(f"Low-freq equivalent L_eq = {sp.factor(Leq_low)}")
    print("ALL Q1 CHECKS PASSED.")


if __name__ == "__main__":
    main()
