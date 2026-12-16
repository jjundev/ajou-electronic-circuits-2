#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q2 (Ch 12, P12.50: BJT CE+EF V-C, V_A < inf)."""
import sympy as sp

gm1, gm2, rpi1, rpi2, ro1, ro2, RC, RF = sp.symbols(
    'g_m1 g_m2 r_pi1 r_pi2 r_O1 r_O2 R_C R_F', positive=True
)
beta2 = gm2 * rpi2

def par(*args):
    return 1 / sum(1 / a for a in args)

# === 1. Two-port feedback loading analysis (Razavi method) ===
# V-C (shunt-shunt): both duplicates shorted -> RF to GND at input AND output
R_in_open = par(RF, rpi1)
R_E2 = par(ro2, RF)
R_in2 = rpi2 + (beta2 + 1) * R_E2
R_L1 = par(RC, ro1, R_in2)

# Forward chain: I_in -> v_A -> v_X -> v_out
vA_over_Iin = R_in_open
vX_over_vA = -gm1 * R_L1
vout_over_vX = (beta2 + 1) * R_E2 / (rpi2 + (beta2 + 1) * R_E2)
vout_over_vX_approx = R_E2 / (1 / gm2 + R_E2)
A_open = sp.simplify(vA_over_Iin * vX_over_vA * vout_over_vX)

# Open-loop output resistance: looking into V_out with I_in = 0
# Looking up into Q2 emitter with base resistance R_X = RC || ro1:
# Test voltage vt at V_out, i_b2 = -vt / (rpi2 + R_X), i_e2 = -(beta2+1)*i_b2 = vt*(beta2+1)/(rpi2 + R_X)
# Plus vt/ro2 + vt/RF -> R_out_open = RF || ro2 || (rpi2 + RC||ro1)/(beta2+1)
R_X = par(RC, ro1)
R_e2 = (rpi2 + R_X) / (beta2 + 1)
R_e2_approx = 1 / gm2 + R_X / beta2
R_out_open = par(RF, ro2, R_e2)
R_out_open_approx = par(RF, ro2, R_e2_approx)

# Feedback factor: V-C with port 2 shorted -> I_2 = -V_1 / R_F -> K = -1/R_F
K = -1 / RF
loop_gain = sp.simplify(K * A_open)
A_closed = sp.simplify(A_open / (1 + loop_gain))
R_in_closed = sp.simplify(R_in_open / (1 + loop_gain))
R_out_closed = sp.simplify(R_out_open / (1 + loop_gain))

# === 2. Exact closed-loop nodal KCL (without feedback approximation) ===
I_in, v_A, v_X, v_out = sp.symbols('I_in v_A v_X v_out')
# Node A (Q1 base): I_in = v_A/rpi1 + (v_A - v_out)/RF
eqA = v_A / rpi1 + (v_A - v_out) / RF - I_in
# Node X (Q1 collector = Q2 base): gm1*v_A + v_X/RC + v_X/ro1 + (v_X - v_out)/rpi2 = 0
eqX = gm1 * v_A + v_X / RC + v_X / ro1 + (v_X - v_out) / rpi2
# Node V_out (Q2 emitter): (v_out - v_X)/rpi2 - gm2*(v_X - v_out) + v_out/ro2 + (v_out - v_A)/RF = 0
eqO = (v_out - v_X) / rpi2 - gm2 * (v_X - v_out) + v_out / ro2 + (v_out - v_A) / RF
sol_cl = sp.solve([eqA, eqX, eqO], [v_A, v_X, v_out])
A_exact = sp.simplify(sol_cl[v_out] / I_in)
Rin_exact = sp.simplify(sol_cl[v_A] / I_in)

# Exact closed-loop output resistance (I_in = 0, inject i_t into V_out)
i_t = sp.Symbol('i_t')
sol_ro = sp.solve([
    v_A / rpi1 + (v_A - v_out) / RF,
    gm1 * v_A + v_X / RC + v_X / ro1 + (v_X - v_out) / rpi2,
    (v_out - v_X) / rpi2 - gm2 * (v_X - v_out) + v_out / ro2 + (v_out - v_A) / RF - i_t,
], [v_A, v_X, v_out])
Rout_exact = sp.simplify(sol_ro[v_out] / i_t)

# Check numerical agreement with realistic BJT values (1 mA, beta=100, VA=50V)
vals = {
    gm1: sp.Rational(1, 26),
    gm2: sp.Rational(1, 26),
    rpi1: sp.Rational(2600),
    rpi2: sp.Rational(2600),
    ro1: sp.Rational(50000),
    ro2: sp.Rational(50000),
    RC: sp.Rational(5000),
    RF: sp.Rational(2000),
}
print("=== Numerical check (1 mA, beta=100, VA=50V, RC=5k, RF=2k) ===")
print(f"A_open       = {float(A_open.subs(vals)):.2f} ohm (negative -> negative feedback)")
print(f"K*A_open     = {float(loop_gain.subs(vals)):.4f} (positive!)")
print(f"A_closed (2-port) = {float(A_closed.subs(vals)):.4f} ohm vs Exact = {float(A_exact.subs(vals)):.4f} ohm")
print(f"Rin_cl   (2-port) = {float(R_in_closed.subs(vals)):.4f} ohm vs Exact = {float(Rin_exact.subs(vals)):.4f} ohm")
print(f"Rout_cl  (2-port) = {float(R_out_closed.subs(vals)):.4f} ohm vs Exact = {float(Rout_exact.subs(vals)):.4f} ohm")

# Verify exact R_in_closed and R_out_closed identities!
# In shunt-shunt with bilateral RF, the ONLY neglected term in 2-port is forward transmission through RF (1/RF vs gm1*...).
# Check that as RF -> oo, A_closed -> A_open (no feedback), R_in_closed -> rpi1, R_out_closed -> ro2 || (rpi2+RC||ro1)/(beta2+1)
assert sp.simplify(sp.limit(R_in_open, RF, sp.oo) - rpi1) == 0
assert sp.simplify(sp.limit(R_out_open, RF, sp.oo) - par(ro2, R_e2)) == 0
assert sp.simplify(sp.limit(loop_gain, RF, sp.oo)) == 0
# Relative error between 2-port and exact at realistic values should be < 0.5%
assert abs(float(A_closed.subs(vals)) - float(A_exact.subs(vals))) / abs(float(A_exact.subs(vals))) < 0.01
assert abs(float(R_in_closed.subs(vals)) - float(Rin_exact.subs(vals))) / abs(float(Rin_exact.subs(vals))) < 0.01
assert abs(float(R_out_closed.subs(vals)) - float(Rout_exact.subs(vals))) / abs(float(Rout_exact.subs(vals))) < 0.01
# Relative error of beta2 >> 1 emitter resistance & EF gain forms at beta2=100
rel_err_re2 = abs(float(R_e2_approx.subs(vals)) - float(R_e2.subs(vals))) / abs(float(R_e2.subs(vals)))
rel_err_rout = abs(float(R_out_open_approx.subs(vals)) - float(R_out_open.subs(vals))) / abs(float(R_out_open.subs(vals)))
rel_err_ef_gain = abs(float(vout_over_vX_approx.subs(vals)) - float(vout_over_vX.subs(vals))) / abs(float(vout_over_vX.subs(vals)))
print(f"R_e2 approx err = {rel_err_re2*100:.3f}%, R_out_open approx err = {rel_err_rout*100:.3f}%, EF gain approx err = {rel_err_ef_gain*100:.4f}%")
assert rel_err_re2 < 0.015 and rel_err_rout < 0.015 and rel_err_ef_gain < 0.005
print("Limits & <1% 2-port vs exact KCL agreement: PASS")
print("Q2 ALL CHECKS PASSED")
