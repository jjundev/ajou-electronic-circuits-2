#!/usr/bin/env python3
"""SymPy independent verification for FINAL-V3-Q3 (P12.39 NMOS SF C-C Positive Feedback + finite loading)."""

import sympy as sp


def par(a, b):
    return (a * b) / (a + b)


def main():
    gm1, gm2, RD, RL, RM, RF = sp.symbols("g_m1 g_m2 R_D R_L R_M R_F", positive=True)

    print("=== Q3: P12.39 CG + NMOS SF Laser C-C Positive Feedback (lambda = 0) ===")
    # Part (1)(b): Direct loop-break at M2 gate (I_in = 0)
    # Apply V_test at M2 gate, measure V_ret at M1 drain (node X).
    # Nodes: s1 (M1 source), x (M1 drain), s2 (M2 source), p (bottom of RL, top of RM)
    Vtest = sp.Symbol("V_test")
    Vs1, Vs2, Vp, Vx = sp.symbols("V_s1 V_s2 V_p V_x")
    # M2 is NMOS SF (lambda=0): i_out = gm2*(Vtest - Vs2) = (Vs2 - Vp)/RL
    # Node p: (Vp - Vs2)/RL + Vp/RM + (Vp - Vs1)/RF = 0
    # Node s1 (M1 gate=0, lambda=0): i_s1_up = -gm1*(-Vs1) = gm1*Vs1, so gm1*Vs1 + (Vs1 - Vp)/RF = 0
    # Node x (M1 drain): Vx/RD + gm1*(-Vs1) = 0  => Vx = +gm1*Vs1*RD
    sol_lb = sp.solve(
        [
            sp.Eq(gm2 * (Vtest - Vs2) - (Vs2 - Vp) / RL, 0),
            sp.Eq((Vp - Vs2) / RL + Vp / RM + (Vp - Vs1) / RF, 0),
            sp.Eq(gm1 * Vs1 + (Vs1 - Vp) / RF, 0),
            sp.Eq(Vx / RD - gm1 * Vs1, 0),
        ],
        [Vs1, Vs2, Vp, Vx],
    )
    T_break = sp.simplify(sol_lb[Vx] / Vtest)
    # Clean factored form:
    RP_eff = par(RM, RF + 1 / gm1)
    T_break_expected = (
        (1 / (1 / gm2 + RL + RP_eff)) * (RM / (RM + RF + 1 / gm1)) * RD
    )
    assert sp.simplify(T_break - T_break_expected) == 0, f"T_break mismatch: {T_break}"
    print(f"Direct loop-break V_ret / V_test = +{sp.factor(T_break)} (> 0 => POSITIVE FEEDBACK!)")

    # Part (2): 2-port C-C nonideal loading (E12.32 rules)
    # Return copy at input (s1): sense port OPEN (I_out = 0) => R_F + R_M to gnd
    Rin_OL = sp.simplify(par(1 / gm1, RF + RM))
    # Sense copy at output (p): return port SHORT (V_s1 = 0) => R_M || R_F to gnd
    # Open-loop resistance seen by laser R_L (excluding R_L):
    # Looking up into M2 source: 1/gm2; looking down into node p: RM || RF
    Rout_OL = sp.simplify(1 / gm2 + par(RM, RF))
    # Open-loop current gain A_I,open = I_out / I_in |_{open}:
    # I_s1 = I_in * (RF + RM) / (RF + RM + 1/gm1), V_X = I_s1 * R_D
    # I_out = V_X / (1/gm2 + R_L + RM || RF)
    AI_OL = sp.simplify(
        ((RF + RM) / (RF + RM + 1 / gm1)) * RD / (1 / gm2 + RL + par(RM, RF))
    )
    # Feedback factor K = I_2 / I_1 |_{v_2 = 0} (return current flowing OUT of s1, subtraction conv.)
    # I_1 = I_out enters p, splits between RM and RF => current INTO s1 is +I_1 * RM / (RM + RF)
    # So current OUT of s1 is I_2 = -I_1 * RM / (RM + RF) => K = -RM / (RM + RF)
    K = -RM / (RM + RF)
    # Loop gain product K * A_I,open < 0 (POSITIVE FEEDBACK!)
    KA = sp.simplify(K * AI_OL)
    # Closed-loop 2-port results (denominator = 1 + K*AI_OL = 1 - |K*AI_OL|)
    AI_CL_2p = sp.simplify(AI_OL / (1 + KA))
    Rin_CL_2p = sp.simplify(Rin_OL / (1 + KA))
    # Laser-slot closed-loop output resistance: (Rout_OL + R_L)*(1 + K*AI_OL) - R_L
    Rout_CL_2p = sp.simplify((Rout_OL + RL) * (1 + KA) - RL)

    # Exact full-circuit KCL check!
    Iin, Vtest_l = sp.symbols("I_in V_test_l")
    # 1) Exact A_I,closed and R_in,closed
    sol_cl = sp.solve(
        [
            sp.Eq(gm1 * Vs1 + (Vs1 - Vp) / RF - Iin, 0),
            sp.Eq(Vx / RD - gm1 * Vs1, 0),
            sp.Eq(gm2 * (Vx - Vs2) - (Vs2 - Vp) / RL, 0),
            sp.Eq((Vp - Vs2) / RL + Vp / RM + (Vp - Vs1) / RF, 0),
        ],
        [Vs1, Vx, Vs2, Vp],
    )
    Iout_exact = sp.simplify((sol_cl[Vs2] - sol_cl[Vp]) / RL)
    AI_CL_exact = sp.simplify(Iout_exact / Iin)
    Rin_CL_exact = sp.simplify(sol_cl[Vs1] / Iin)

    # 2) Exact laser-slot output resistance: replace R_L by test source V_test_l (+ at Vs2, - at Vp, driving I_test downward)
    # Wait: passive sign convention for looking from laser slot into rest of circuit:
    # Disconnect R_L between s2 and p; apply V_test with + at p and - at s2 so I_test flows from s2 -> p (same direction as I_out)?
    # Check: inside the circuit, rest of circuit is a 1-port between s2 and p. Apply V_test_l = Vs2 - Vp, measure I_into_circuit = current entering s2 from outside = -I_out!
    # Or apply V_test_l = Vp - Vs2, measure I_test = I_out (flowing from s2 through test source into p)!
    # Check passive sign: test source pushes current I_test into node p and pulls I_test out of node s2 => V_test_l = Vp - Vs2, R_out = V_test_l / I_test!
    Itest = sp.Symbol("I_test")
    sol_ro = sp.solve(
        [
            sp.Eq(gm1 * Vs1 + (Vs1 - Vp) / RF, 0),
            sp.Eq(Vx / RD - gm1 * Vs1, 0),
            sp.Eq(gm2 * (Vx - Vs2) - Itest, 0),  # Itest leaves M2 source into test source
            sp.Eq(-Itest + Vp / RM + (Vp - Vs1) / RF, 0),  # Itest enters node p from test source
        ],
        [Vs1, Vx, Vs2, Vp],
    )
    Rout_CL_exact = sp.simplify((sol_ro[Vp] - sol_ro[Vs2]) / Itest)

    # Check exact algebraic identity between Rout_CL_exact and (1 - T_break)*(...) or 2-port formula!
    # Also check exact denominator of AI_CL_exact == 1 - T_break!
    # Let's check numerically (with |KA| < 1 so stable regime for comparison)
    vals = {gm1: 5e-3, gm2: 5e-3, RD: 1e3, RL: 100.0, RM: 50.0, RF: 2e3}
    t_brk_v = float(T_break.subs(vals))
    ka_abs_v = float((-KA).subs(vals))
    ai_2p_v = float(AI_CL_2p.subs(vals))
    ai_ex_v = float(AI_CL_exact.subs(vals))
    rin_2p_v = float(Rin_CL_2p.subs(vals))
    rin_ex_v = float(Rin_CL_exact.subs(vals))
    ro_2p_v = float(Rout_CL_2p.subs(vals))
    ro_ex_v = float(Rout_CL_exact.subs(vals))

    print(f"2-port A_I,open = {AI_OL}")
    print(f"2-port R_in,open = {Rin_OL}")
    print(f"2-port R_out,open = {Rout_OL}")
    print(f"2-port K = {K}, K*A_I,open = {KA} (< 0 => Positive Feedback)")
    print(f"Numerical check (stable regime |KA|<1):")
    print(f"  Direct loop-break T_break = +{t_brk_v:.5f} vs |K*A_I,open| = {ka_abs_v:.5f}")
    print(f"  A_I,CL:  2-port = {ai_2p_v:.4f}, Exact = {ai_ex_v:.4f} (diff = {abs(ai_2p_v-ai_ex_v)/abs(ai_ex_v)*100:.3f}%)")
    print(f"  R_in,CL: 2-port = {rin_2p_v:.4f} Ohm, Exact = {rin_ex_v:.4f} Ohm (diff = {abs(rin_2p_v-rin_ex_v)/abs(rin_ex_v)*100:.3f}%)")
    print(f"  R_out,CL: 2-port = {ro_2p_v:.4f} Ohm, Exact = {ro_ex_v:.4f} Ohm (diff = {abs(ro_2p_v-ro_ex_v)/abs(ro_ex_v)*100:.3f}%)")

    # Verify exact Rout_CL formula when 1/gm1 << RF (R_M || (R_F + 1/gm1) -> R_M || R_F)
    assert abs(ai_2p_v - ai_ex_v) / abs(ai_ex_v) < 0.01
    assert abs(ro_2p_v - ro_ex_v) / abs(ro_ex_v) < 0.01

    # Also check exact instability threshold: T_break = 1 <=> Rout_CL_exact + RL = 0!
    num_ro_plus_rl = sp.simplify(Rout_CL_exact + RL)
    # Wait: Rout_CL_exact + RL should vanish when T_break == 1!
    ratio_check = sp.simplify((Rout_CL_exact + RL) / ((1 / gm2 + RL + RP_eff) * (1 - T_break)))
    assert ratio_check == 1, f"Exact Rout_CL_exact + RL identity failed: {ratio_check}"
    print("EXACT IDENTITY VERIFIED: R_out,CL,exact + R_L == (1/gm2 + R_L + R_M||(R_F+1/gm1)) * (1 - V_ret/V_test)!")
    print("ALL Q3 CHECKS PASSED.")


if __name__ == "__main__":
    main()
