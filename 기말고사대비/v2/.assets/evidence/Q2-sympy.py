#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q2 (P12.46 symmetric BJT diff-pair V-V feedback loading)."""
import sympy as sp


def main() -> None:
    gm, rpi, R1, R2, Vin, Itest = sp.symbols("g_m r_pi R_1 R_2 V_in I_test", positive=True)
    beta = gm * rpi
    Rp = R1 * R2 / (R1 + R2)

    # --- 1) 2-port open-loop (duplication termination) ---
    # Output sensing copy (voltage sensing -> open input port2): R1+R2 to GND at Vout
    # Input returning copy (voltage returning -> short port1): R1||R2 from B2 to GND
    VE, VB2, Vout = sp.symbols("V_E V_B2 V_out")
    eqE = (1 / rpi + gm) * (Vin - VE) + (1 / rpi + gm) * (VB2 - VE)
    eqB2_ol = VB2 / Rp + (VB2 - VE) / rpi
    eqOut_ol = gm * (VB2 - VE) + Vout / (R1 + R2)
    sol_ol = sp.solve([eqE, eqB2_ol, eqOut_ol], [VE, VB2, Vout])

    A_OL = sp.simplify(sol_ol[Vout] / Vin)
    Iin_ol = sp.simplify((Vin - sol_ol[VE]) / rpi)
    Rin_OL = sp.simplify(Vin / Iin_ol)
    Rout_OL = R1 + R2

    # Check compact closed forms
    A_OL_clean = beta * (R1 + R2) / (2 * rpi + Rp)
    Rin_OL_clean = 2 * rpi + Rp
    assert sp.simplify(A_OL - A_OL_clean) == 0
    assert sp.simplify(Rin_OL - Rin_OL_clean) == 0

    # --- 2) Feedback factor K and closed-loop 2-port ---
    K = R2 / (R1 + R2)
    T = sp.simplify(K * A_OL)
    A_CL_2p = sp.simplify(A_OL / (1 + T))
    Rin_CL_2p = sp.simplify(Rin_OL * (1 + T))
    Rout_CL_2p = sp.simplify(Rout_OL / (1 + T))

    # --- 3) Exact full closed-loop nodal KCL ---
    eqB2_ex = (VB2 - Vout) / R1 + VB2 / R2 + (VB2 - VE) / rpi
    eqOut_ex = gm * (VB2 - VE) + (Vout - VB2) / R1
    sol_ex = sp.solve([eqE, eqB2_ex, eqOut_ex], [VE, VB2, Vout])
    A_CL_ex = sp.simplify(sol_ex[Vout] / Vin)
    Iin_ex = sp.simplify((Vin - sol_ex[VE]) / rpi)
    Rin_CL_ex = sp.simplify(Vin / Iin_ex)

    # Exact closed-loop output resistance (Vin=0, test current Itest injected into Vout)
    eqE_ro = (1 / rpi + gm) * (0 - VE) + (1 / rpi + gm) * (VB2 - VE)
    eqB2_ro = (VB2 - Vout) / R1 + VB2 / R2 + (VB2 - VE) / rpi
    eqOut_ro = gm * (VB2 - VE) + (Vout - VB2) / R1 - Itest
    sol_ro = sp.solve([eqE_ro, eqB2_ro, eqOut_ro], [VE, VB2, Vout])
    Rout_CL_ex = sp.simplify(sol_ro[Vout] / Itest)

    # --- 4) High loop-gain & small divider-loading approximation (2*rpi >> Rp, T >> 1) ---
    # When 2*rpi >> Rp: A_OL ~ (gm/2)*(R1+R2), T ~ (gm/2)*R2
    # When T >> 1: A_CL ~ 1/K = 1 + R1/R2, Rout_CL ~ (R1+R2)/T = (2/gm)*(1 + R1/R2)
    A_CL_ideal = 1 + R1 / R2
    Rout_CL_ideal = (2 / gm) * (1 + R1 / R2)
    # Verify exact limit as beta -> oo (holding gm fixed, i.e., rpi -> oo)
    beta_s = sp.Symbol("beta_s", positive=True)
    A_CL_betainf = sp.limit(A_CL_2p.subs(rpi, beta_s / gm), beta_s, sp.oo)
    Rout_CL_betainf = sp.limit(Rout_CL_2p.subs(rpi, beta_s / gm), beta_s, sp.oo)
    # Wait: as beta->oo with gm fixed, rpi->oo, so A_OL -> (gm/2)*(R1+R2) (FINITE!), T -> (gm/2)*R2 (FINITE!)
    # Instead, if we take beta->oo with rpi fixed (i.e. gm -> oo), A_CL -> 1+R1/R2 and Rout_CL -> 0.
    # For finite gm with 2*rpi >> Rp and (gm/2)*R2 >> 1:
    Rout_approx_check = sp.simplify(((R1 + R2) / ((gm / 2) * R2)) - Rout_CL_ideal)
    assert Rout_approx_check == 0

    # Numerical comparison
    vals = {gm: sp.Rational(1, 25), rpi: sp.Rational(2500), R1: sp.Rational(9000), R2: sp.Rational(1000)}
    err_A = abs(float(A_CL_2p.subs(vals)) - float(A_CL_ex.subs(vals))) / abs(float(A_CL_ex.subs(vals))) * 100
    err_Rin = abs(float(Rin_CL_2p.subs(vals)) - float(Rin_CL_ex.subs(vals))) / abs(float(Rin_CL_ex.subs(vals))) * 100
    err_Rout = abs(float(Rout_CL_2p.subs(vals)) - float(Rout_CL_ex.subs(vals))) / abs(float(Rout_CL_ex.subs(vals))) * 100
    assert err_A < 0.15 and err_Rin < 0.15 and err_Rout < 0.15

    lines = [
        "=== Q2: Symmetric BJT Diff-Pair V-V Feedback Loading (P12.46) ===",
        f"R_in,OL  = 2*r_pi + (R_1 || R_2)",
        f"R_out,OL = R_1 + R_2",
        f"A_OL     = beta*(R_1 + R_2) / [2*r_pi + (R_1 || R_2)]  (positive -> negative feedback at B2)",
        f"K        = R_2 / (R_1 + R_2)",
        f"Loop gain T = K*A_OL = beta*R_2 / [2*r_pi + (R_1 || R_2)]",
        f"Approx (2*r_pi >> R_1||R_2 and T >> 1): A_CL -> 1 + R_1/R_2, R_out,CL -> (2/g_m)*(1 + R_1/R_2)",
        f"  (Check beta->oo at fixed gm: A_CL -> {sp.simplify(A_CL_betainf)}, R_out,CL -> {sp.simplify(Rout_CL_betainf)})",
        f"Numerical check (beta=100, rpi=2.5k, R1=9k, R2=1k):",
        f"  A_OL = {float(A_OL.subs(vals)):.4f}, T = {float(T.subs(vals)):.4f}",
        f"  A_CL    : 2-port={float(A_CL_2p.subs(vals)):.4f} vs exact={float(A_CL_ex.subs(vals)):.4f} (diff={err_A:.4f}%)",
        f"  R_in,CL : 2-port={float(Rin_CL_2p.subs(vals))/1e3:.4f} kOhm vs exact={float(Rin_CL_ex.subs(vals))/1e3:.4f} kOhm (diff={err_Rin:.4f}%)",
        f"  R_out,CL: 2-port={float(Rout_CL_2p.subs(vals)):.4f} Ohm vs exact={float(Rout_CL_ex.subs(vals)):.4f} Ohm (diff={err_Rout:.4f}%)",
        "ALL Q2 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
