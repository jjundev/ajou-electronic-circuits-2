#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q1 (E11.18 CS direct vs Miller/dominant + E11.22 SF exact H(s))."""
import math
import sympy as sp


def verify_q1_part1() -> list[str]:
    out = ["=== Q1(1): CS Stage Direct Analysis vs Miller & Dominant-Pole (E11.18) ==="]
    s = sp.Symbol("s")
    RS, RD, gm, CGS, CGD, CDB, Vin = sp.symbols("R_S R_D g_m C_GS C_GD C_DB V_in", positive=True)
    VX, Vout = sp.symbols("V_X V_out")

    # Nodal KCL at X and Vout
    eqX = (VX - Vin) / RS + s * CGS * VX + s * CGD * (VX - Vout)
    eqOut = gm * VX + Vout / RD + s * CDB * Vout + s * CGD * (Vout - VX)
    sol = sp.solve([eqX, eqOut], [VX, Vout])
    H = sp.simplify(sol[Vout] / Vin)

    a_expr = RS * RD * (CGS * CGD + CDB * CGD + CGS * CDB)
    b_expr = (1 + gm * RD) * CGD * RS + RS * CGS + RD * (CGD + CDB)
    H_expected = (CGD * s - gm) * RD / (a_expr * s**2 + b_expr * s + 1)
    assert sp.simplify(H - H_expected) == 0, f"H mismatch: {sp.simplify(H - H_expected)}"

    # Zero
    z_expr = sp.solve(sp.numer(H_expected), s)[0]
    assert sp.simplify(z_expr - gm / CGD) == 0

    vals = {
        RS: sp.Rational(200),
        RD: sp.Rational(2000),
        gm: sp.Rational(1, 150),
        CGS: sp.Rational(250, 10**15),
        CGD: sp.Rational(80, 10**15),
        CDB: sp.Rational(100, 10**15),
    }

    gmRD = float((gm * RD).subs(vals))
    Av0_dB = 20 * math.log10(gmRD)

    # (a) Miller approximation
    Cin_M = float((CGS + (1 + gm * RD) * CGD).subs(vals))
    Cout_M = float((CDB + (1 + 1 / (gm * RD)) * CGD).subs(vals))
    f_pin_M = 1.0 / (2 * math.pi * float(vals[RS]) * Cin_M)
    f_pout_M = 1.0 / (2 * math.pi * float(vals[RD]) * Cout_M)

    # (b) Exact direct analysis
    a_val = float(a_expr.subs(vals))
    b_val = float(b_expr.subs(vals))
    fz = float((gm / CGD).subs(vals)) / (2 * math.pi)
    disc = math.sqrt(b_val**2 - 4 * a_val)
    wp1_ex = (b_val - disc) / (2 * a_val)
    wp2_ex = (b_val + disc) / (2 * a_val)
    fp1_ex = wp1_ex / (2 * math.pi)
    fp2_ex = wp2_ex / (2 * math.pi)

    # (c) Dominant-pole approximation
    fp1_dp = 1.0 / (2 * math.pi * b_val)
    fp2_dp = (b_val / a_val) / (2 * math.pi)

    out.append(f"DC gain |Av0| = gm*RD = {gmRD:.4f} ({Av0_dB:.2f} dB)")
    out.append(f"(a) Miller: Cin={Cin_M*1e15:.2f} fF -> fp,in={f_pin_M/1e6:.2f} MHz; Cout={Cout_M*1e15:.2f} fF -> fp,out={f_pout_M/1e6:.2f} MHz")
    out.append(f"(b) Exact: a={a_val:.4e} s^2, b={b_val:.4e} s, fz=+{fz/1e9:.2f} GHz (RHP)")
    out.append(f"    Exact poles: fp1={fp1_ex/1e6:.2f} MHz, fp2={fp2_ex/1e9:.3f} GHz (pole splitting)")
    out.append(f"(c) Dominant-pole: fp1={fp1_dp/1e6:.2f} MHz, fp2={fp2_dp/1e9:.3f} GHz")
    out.append("Part 1 ASSERTIONS PASSED")
    return out


def verify_q1_part2() -> list[str]:
    out = ["", "=== Q1(2): Current-Source-Biased Source Follower Exact H(s) (E11.22) ==="]
    s = sp.Symbol("s")
    RS, gm1, CGS1, CGD1, CSB1, CGD2, CDB2, Vin = sp.symbols(
        "R_S g_m1 C_GS1 C_GD1 C_SB1 C_GD2 C_DB2 V_in", positive=True
    )
    CL = CSB1 + CGD2 + CDB2
    VX, Vout = sp.symbols("V_X V_out")

    # M1: D=VDD(AC gnd), G=X, S=Vout. M2: D=Vout, G=Vb(AC gnd), S=GND.
    # Surviving caps: CGD1 (X-GND), CGS1 (X-Vout), CSB1+CGD2+CDB2 (Vout-GND)
    # Shorted (both ends AC gnd): CDB1 (VDD-GND), CGS2 (Vb-GND), CSB2 (GND-GND)
    eqX = (VX - Vin) / RS + s * CGD1 * VX + s * CGS1 * (VX - Vout)
    eqOut = s * CGS1 * (Vout - VX) - gm1 * (VX - Vout) + s * CL * Vout
    sol = sp.solve([eqX, eqOut], [VX, Vout])
    H = sp.simplify(sol[Vout] / Vin)

    a_expr = (RS / gm1) * (CGD1 * CGS1 + (CGD1 + CGS1) * CL)
    b_expr = RS * CGD1 + (CGS1 + CL) / gm1
    H_expected = (1 + (CGS1 / gm1) * s) / (a_expr * s**2 + b_expr * s + 1)
    assert sp.simplify(H - H_expected) == 0, f"SF H mismatch: {sp.simplify(H - H_expected)}"

    # Verify textbook Eq. (11.121) typo has CGD1 instead of CGS1 in numerator of 1/gm1 term
    b_typo = RS * CGD1 + (CGD1 + CL) / gm1
    assert sp.simplify(b_expr - b_typo) != 0

    z_sf = sp.solve(sp.numer(H_expected), s)[0]
    assert sp.simplify(z_sf + gm1 / CGS1) == 0

    out.append("Eliminated caps (both terminals AC ground): C_DB1, C_GS2, C_SB2")
    out.append("Effective output-node capacitance: C_L = C_SB1 + C_GD2 + C_DB2")
    out.append(f"H(s) = (1 + (C_GS1/g_m1)*s) / (a*s^2 + b*s + 1)")
    out.append(f"a = (R_S/g_m1) * [C_GD1*C_GS1 + (C_GD1 + C_GS1)*(C_SB1 + C_GD2 + C_DB2)]")
    out.append(f"b = R_S*C_GD1 + (C_GS1 + C_SB1 + C_GD2 + C_DB2)/g_m1  [Razavi Eq.11.121 typo corrected]")
    out.append(f"Zero: s_z = -g_m1/C_GS1 (LHP zero, |w_z| = g_m1/C_GS1)")
    out.append("Part 2 ASSERTIONS PASSED")
    return out


if __name__ == "__main__":
    lines = verify_q1_part1() + verify_q1_part2()
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
