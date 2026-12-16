#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q3 (Ch 12, P12.53: MOS C-C Laser Driver, I1 current source)."""
import sympy as sp

gm1, gm2, RD, RF, RL, ro2, RM = sp.symbols(
    'g_m1 g_m2 R_D R_F R_L r_O2 R_M', positive=True
)

def par(*args):
    return 1 / sum(1 / a for a in args)

# === 1. Two-port loading analysis for P12.53 (RM -> oo) ===
# Input duplicate (sensing port open): RF open -> no loading on node A
R_in_open = 1 / gm1
# Output duplicate (returning port shorted): RF to ground at node P
# Forward gain: V_X/I_in = +R_D (100% of I_in enters M1 source, lambda1=0)
# M2 drain voltage V_D = -gm2 * V_X * (ro2 || (RL + RF)), I_out = V_D / (RL + RF)
A_open = sp.simplify(-gm2 * RD * ro2 / (ro2 + RL + RF))
# Open-loop output resistance (laser RL removed, between M2 drain and node P)
R_out_open = ro2 + RF
# Feedback factor: inject I_1 into port 1 (node P) with port 2 (node A) shorted -> all I_1 flows through RF to GND
K = sp.Integer(-1)
loop_gain = sp.simplify(K * A_open)
assert sp.simplify(loop_gain - gm2 * RD * ro2 / (ro2 + RL + RF)) == 0

A_closed = sp.simplify(A_open / (1 + loop_gain))
R_in_closed = sp.simplify(R_in_open / (1 + loop_gain))
# Laser-slot closed-loop output resistance (exact Blackman / solution-style formula):
R_out_closed_exact_formula = sp.simplify((R_out_open + RL) * (1 + loop_gain) - RL)
# Razavi textbook approx without RL shift:
R_out_closed_razavi = sp.simplify(R_out_open * (1 + loop_gain))

# === 2. Verify RM -> oo limit of E12.32 matches P12.53 identically ===
A_open_E1232 = ((RF + RM) * RD / (RF + RM + 1 / gm1)) * (-gm2 * ro2 / (ro2 + RL + par(RM, RF)))
Rin_E1232 = par(1 / gm1, RF + RM)
Rout_E1232 = ro2 + par(RF, RM)
K_E1232 = -RM / (RM + RF)
assert sp.simplify(sp.limit(A_open_E1232, RM, sp.oo) - A_open) == 0
assert sp.simplify(sp.limit(Rin_E1232, RM, sp.oo) - R_in_open) == 0
assert sp.simplify(sp.limit(Rout_E1232, RM, sp.oo) - R_out_open) == 0
assert sp.simplify(sp.limit(K_E1232, RM, sp.oo) - K) == 0
print("RM -> oo limit of E12.32 == P12.53: PASS")

# === 3. Exact full closed-loop KCL check (no feedback approximation!) ===
I_in, v_A, v_X, v_D, v_P, I_out = sp.symbols('I_in v_A v_X v_D v_P I_out')
# Node A (M1 source): current into M1 source is -gm1*v_A (since v_gs1 = -v_A, drain current = -gm1*v_A downward)
# KCL at A: I_in + (v_P - v_A)/RF = -gm1*v_A  (Wait: I_in enters A, M1 source draws -gm1*v_A up to drain -> actually v_s = v_A -> i_d1 = gm1*(0 - v_A) = -gm1*v_A flowing from D to S, i.e., +gm1*v_A flowing UP from S to D!)
# Let's check sign carefully: for CG M1 (G=0, S=v_A, D=v_X), v_gs1 = -v_A, i_d1 (D->S) = gm1*v_gs1 = -gm1*v_A.
# So current leaving A UP into M1 source is -i_d1 = +gm1*v_A.
# Current arriving at X from M1 drain is i_d1? Wait: if +gm1*v_A goes UP into M1 source, it leaves M1 drain into X:
# Current from VDD through RD to X is -v_X/RD; leaving X down into M1 drain is -gm1*v_A -> KCL at X: v_X/RD - gm1*v_A = 0 -> v_X = +gm1*RD*v_A!
# Check: if I_in flows into A (no RF), gm1*v_A = I_in -> v_A = I_in/gm1 -> v_X = +I_in*RD! Sign 100% consistent!
# M2 is PMOS (S=0 AC, G=v_X, D=v_D): v_sg2 = -v_X -> i_d2 (S->D, downward into v_D) = gm2*v_sg2 = -gm2*v_X.
# Wait: current leaving v_D down into Laser is I_out = (v_D - v_P)/RL.
# Also ro2 connects v_D to AC GND: current from v_D to GND is v_D/ro2.
# KCL at v_D: -gm2*v_X = v_D/ro2 + I_out  (i_d2 enters v_D, leaves via ro2 and Laser).
# KCL at v_P (I1 is AC open): I_out = (v_P - v_A)/RF.
# KCL at v_A: I_in + I_out = gm1*v_A. (Since (v_P - v_A)/RF = I_out enters A!)
eq_A = gm1 * v_A - I_in - I_out
eq_X = v_X / RD - gm1 * v_A
eq_D = -gm2 * v_X - v_D / ro2 - I_out
eq_P = (v_P - v_A) / RF - I_out
eq_L = (v_D - v_P) / RL - I_out
sol_ex = sp.solve([eq_A, eq_X, eq_D, eq_P, eq_L], [v_A, v_X, v_D, v_P, I_out])
A_cl_exact = sp.simplify(sol_ex[I_out] / I_in)
Rin_cl_exact = sp.simplify(sol_ex[v_A] / I_in)

# Exact closed-loop output resistance seen by Laser (replace RL with test voltage source v_t between v_D and v_P, I_in=0)
v_t, i_t = sp.symbols('v_t i_t')
# Inject i_t into v_D and extract i_t from v_P (so v_D - v_P = v_t, and current down through test source = -i_t, wait:
# Standard test source replaces Laser: connect v_t (+) at v_D, (-) at v_P, i_t flows out of (+) into v_D and returns from v_P into (-).
# Then current leaving v_D into circuit is i_t -> KCL at v_D: -gm2*v_X + i_t = v_D/ro2.
# At v_P: i_t leaves v_P into (-) terminal -> KCL at v_P: (v_A - v_P)/RF = i_t -> (v_P - v_A)/RF = -i_t.
# At v_A: current arriving from RF is -i_t -> gm1*v_A = -i_t.
sol_rout = sp.solve([
    gm1 * v_A + i_t,
    v_X / RD - gm1 * v_A,
    -gm2 * v_X + i_t - v_D / ro2,
    (v_P - v_A) / RF + i_t,
    v_D - v_P - v_t,
], [v_A, v_X, v_D, v_P, i_t])
Rout_cl_exact = sp.simplify(v_t / sol_rout[i_t])

print("A_closed (2-port) =", A_closed)
print("A_closed (exact)  =", A_cl_exact)
print("Rout_cl (formula) =", R_out_closed_exact_formula)
print("Rout_cl (exact)   =", Rout_cl_exact)

# Check exact vs 2-port difference for Rout_cl!
diff_rout = sp.simplify(Rout_cl_exact - R_out_closed_exact_formula)
print("Rout_cl_exact - (Rout_OL + RL)(1 - A_OL) + RL =", diff_rout)
# Notice the exact formula has 1/gm1 term (series feedback voltage drop at v_A)!
# Check numerical values (gm1=10mS, gm2=10mS, RD=2k, ro2=20k, RF=1k, RL=50)
vals = {gm1: sp.Rational(1, 100), gm2: sp.Rational(1, 100), RD: 2000, ro2: 20000, RF: 1000, RL: 50}
print(f"\nNumeric check (gm1=gm2=10mS, RD=2k, ro2=20k, RF=1k, RL=50):")
print(f"A_open    = {float(A_open.subs(vals)):.4f} A/A")
print(f"A_cl 2p   = {float(A_closed.subs(vals)):.5f} vs exact = {float(A_cl_exact.subs(vals)):.5f}")
print(f"Rin_cl 2p = {float(R_in_closed.subs(vals)):.4f} vs exact = {float(Rin_cl_exact.subs(vals)):.4f}")
print(f"Rout_cl formula = {float(R_out_closed_exact_formula.subs(vals)):.1f} ohm")
print(f"Rout_cl exact   = {float(Rout_cl_exact.subs(vals)):.1f} ohm")
print(f"Rout_cl Razavi  = {float(R_out_closed_razavi.subs(vals)):.1f} ohm")
assert abs(float(R_out_closed_exact_formula.subs(vals)) - float(Rout_cl_exact.subs(vals))) / float(Rout_cl_exact.subs(vals)) < 0.005
assert abs(float(A_closed.subs(vals)) - float(A_cl_exact.subs(vals))) / abs(float(A_cl_exact.subs(vals))) < 0.005
print("2-port vs exact KCL agreement (<0.5%): PASS")
print("Q3 ALL CHECKS PASSED")
