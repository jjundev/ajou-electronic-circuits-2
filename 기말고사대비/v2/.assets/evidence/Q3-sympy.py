#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q3 (P12.52 Op-amp + PNP laser driver C-V feedback, VA<inf)."""
import sympy as sp


def main() -> None:
    A1, gm1, rO1, RL, RM, Vin, Vtest = sp.symbols("A_1 g_m1 r_O1 R_L R_M V_in V_test", positive=True)

    # --- 1) 2-port open-loop (C-V: current sensing -> open output port2; voltage returning -> open input port1) ---
    # Polarity: Vin at (-) of A1, feedback VF at (+) of A1 => V_B1 = A1*(VF - Vin)
    # In open-loop (VF=0): V_B1 = -A1*Vin
    # PNP Q1 (emitter at AC gnd): v_eb1 = -V_B1 = +A1*Vin => dependent collector current downward i_c = gm1*v_eb1 = +gm1*A1*Vin
    # Current divider between rO1 and (RL + RM):
    Gm_OL = A1 * gm1 * rO1 / (rO1 + RL + RM)
    Rin_OL = sp.oo
    # Output resistance seen by laser diode D1 (replace D1 with test voltage source Vtest):
    # Looking up into Q1 collector = rO1; looking down into RM = RM => R_out,OL = rO1 + RM
    Rout_OL = rO1 + RM

    # --- 2) Feedback factor K and closed-loop 2-port ---
    K = RM
    T = sp.simplify(K * Gm_OL)
    Gm_CL_2p = sp.simplify(Gm_OL / (1 + T))
    # Laser slot closed-loop output resistance:
    # Note: In E12.30 (Fig 12.59c), textbook writes Rout_CL = (rO1 + RM)*(1 + RM*Gm_OL)
    # Wait! Let us check BOTH exact closed-loop resistance seen by laser slot (replacing D1 with Vtest)!
    # Exact closed-loop circuit with Vin=0, replace D1 (between C1 and F) with test voltage source Vtest
    # (+ at F, - at C1) driving Itest out of (+) into F (down through RM) and returning from C1 into (-):
    # VF = +Itest * RM, VC1 = VF - Vtest.
    # Downward collector current from Q1 = gm1*v_eb1 - VC1/rO1 = Itest.
    Itest = sp.Symbol("I_test")
    VF = Itest * RM
    VB1 = A1 * VF
    VC1_expr = VF - Vtest
    eq_ro = gm1 * (-VB1) - VC1_expr / rO1 - Itest
    Itest_sol = sp.solve(eq_ro, Itest)[0]
    Rout_CL_exact = sp.simplify(Vtest / Itest_sol)

    # Compare with (Rout_OL + RL)*(1 + K*Gm_OL) - RL!
    Rout_CL_formula = sp.simplify((Rout_OL + RL) * (1 + K * Gm_OL) - RL)
    assert sp.simplify(Rout_CL_exact - Rout_CL_formula) == 0, (
        f"Exact={Rout_CL_exact} vs formula={Rout_CL_formula}"
    )

    # Exact closed-loop transconductance Iout/Vin with D1 = RL:
    Iout = sp.Symbol("I_out")
    VF_cl = Iout * RM
    VB1_cl = A1 * (VF_cl - Vin)
    VC1_cl = Iout * (RL + RM)
    eq_cl = gm1 * (-VB1_cl) - VC1_cl / rO1 - Iout
    Iout_sol = sp.solve(eq_cl, Iout)[0]
    Gm_CL_exact = sp.simplify(Iout_sol / Vin)
    assert sp.simplify(Gm_CL_exact - Gm_CL_2p) == 0, f"Gm mismatch: {Gm_CL_exact} vs {Gm_CL_2p}"

    # Limit A1 -> oo
    Gm_lim = sp.limit(Gm_CL_2p, A1, sp.oo)
    assert sp.simplify(Gm_lim - 1 / RM) == 0

    # Also compare Razavi E12.30 approx (rO1 + RM)*(1 + RM*Gm_OL) vs exact formula
    Rout_E1230_approx = sp.simplify((rO1 + RM) * (1 + RM * Gm_OL))
    vals = {A1: 100, gm1: sp.Rational(1, 25), rO1: 5000, RL: 50, RM: 100}

    lines = [
        "=== Q3: Op-amp + PNP Laser Driver C-V Feedback (P12.52) ===",
        f"G_m,OL     = {Gm_OL}",
        f"R_in,OL    = oo",
        f"R_out,OL   = {Rout_OL}  (seen at laser diode D1 slot)",
        f"K          = {K}",
        f"G_m,CL     = {Gm_CL_2p}  (EXACT == 2-port!)",
        f"R_in,CL    = oo",
        f"R_out,CL   = (R_out,OL + R_L)*(1 + K*G_m,OL) - R_L = {Rout_CL_formula}  (EXACT == KCL!)",
        f"  (Note: simplifies cleanly to r_O1 + R_M + A_1*g_m1*r_O1*R_M; R_L cancels identically!)",
        f"  (Compare E12.30 textbook shorthand (r_O1+R_M)(1+R_M*G_m) at sample vals: exact={float(Rout_CL_exact.subs(vals))/1e6:.4f} MOhm vs shorthand={float(Rout_E1230_approx.subs(vals))/1e6:.4f} MOhm)",
        f"Limit A1 -> oo: G_m,CL -> {Gm_lim}",
        "ALL Q3 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
