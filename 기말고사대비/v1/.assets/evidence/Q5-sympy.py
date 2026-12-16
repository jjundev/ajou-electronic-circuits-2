#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q5 (Ch 15, P15.53: Sallen-Key LPF design + Q sensitivity)."""
import math
import sympy as sp

s = sp.Symbol('s')
R1, R2, R3, R4, C1, C2, K = sp.symbols('R_1 R_2 R_3 R_4 C_1 C_2 K', positive=True)
Vin, VY, VX, Vout = sp.symbols('V_in V_Y V_X V_out')

# Ideal op-amp Sallen-Key LPF KCL
eq_amp = Vout - K * VX
eq_X = (VY - VX) / R2 - s * C2 * VX
eq_Y = (Vin - VY) / R1 - (VY - VX) / R2 - s * C1 * (VY - Vout)
sol = sp.solve([eq_amp, eq_X, eq_Y], [VY, VX, Vout])
H = sp.simplify(sol[Vout] / Vin)

D_exp = R1 * R2 * C1 * C2 * s**2 + ((R1 + R2) * C2 + (1 - K) * R1 * C1) * s + 1
assert sp.simplify(H - K / D_exp) == 0
print("Sallen-Key LPF H(s) exact KCL match: PASS")

# With R1 = R2 = R:
R = sp.Symbol('R', positive=True)
wn_expr = 1 / (R * sp.sqrt(C1 * C2))
inv_Q = sp.simplify(((2 * R * C2 + (1 - K) * R * C1) / (R**2 * C1 * C2)) / wn_expr)
Q_expr = sp.simplify(1 / inv_Q)
print(f"With R1=R2=R: 1/Q = {inv_Q}")

# Case 1: Check C1 = C2 -> Q = 1/(3-K)
Q_eq = sp.simplify(Q_expr.subs(C2, C1))
assert sp.simplify(Q_eq - 1 / (3 - K)) == 0
S_K_Q_eq = sp.simplify((K / Q_eq) * sp.diff(Q_eq, K))
assert sp.simplify(S_K_Q_eq - K / (3 - K)) == 0
print(f"If C1=C2: Q = {Q_eq}, at K=2 -> Q = {Q_eq.subs(K, 2)} (cannot reach Q=1.5!)")
print(f"If C1=C2: S_K^Q = {S_K_Q_eq} = K*Q; oscillation boundary at K = 3 (Q -> oo)")

# Case 2: Design for f_n = 50 MHz, Q = 1.5, K = 2, R1 = R2 = R, C1/C2 = u^2
u = sp.Symbol('u', positive=True)
# 1/Q = 2/u + (1-K)*u = 2/u - u = 2/3
u_sol = sp.solve(sp.Eq(2 / u - u, sp.Rational(2, 3)), u)
u_pos = [sol_i for sol_i in u_sol if sol_i > 0][0]
ratio_C1_C2 = sp.simplify(u_pos**2)
print(f"\nExact u = sqrt(C1/C2) = {u_pos} = {float(u_pos):.6f}")
print(f"Exact C1/C2 = {ratio_C1_C2} = {float(ratio_C1_C2):.6f}")

# Choose C2 = 20 pF (within 10..100 pF; C1 = 25.07 pF also within 10..100 pF!)
C2_val = 20e-12
C1_val = float(ratio_C1_C2) * C2_val
wn_val = 2 * math.pi * 50e6
R_val = 1 / (wn_val * math.sqrt(C1_val * C2_val))

# Verify back-substitution
wn_chk = 1 / (R_val * math.sqrt(C1_val * C2_val))
Q_chk = 1 / (2 * math.sqrt(C2_val / C1_val) - math.sqrt(C1_val / C2_val))
# Also check general S_K^Q at this operating point!
S_K_Q_gen = sp.simplify((K / Q_expr) * sp.diff(Q_expr, K))
S_K_Q_at_design = float(S_K_Q_gen.subs({K: 2, C1: C1_val, C2: C2_val}))
K_osc_design = float(sp.solve(sp.Eq(inv_Q.subs({C1: C1_val, C2: C2_val}), 0), K)[0])

print(f"Design (C2=20 pF): C1 = {C1_val*1e12:.2f} pF, R1 = R2 = {R_val:.2f} ohm, R3/R4 = 1")
print(f"Back-check: f_n = {wn_chk/(2*math.pi*1e6):.4f} MHz, Q = {Q_chk:.6f}")
print(f"At design point: S_K^Q = {S_K_Q_at_design:.4f}, oscillation boundary K_osc = 1 + 2*(C2/C1) = {K_osc_design:.4f}")
assert 10e-12 <= C2_val <= 100e-12 and 10e-12 <= C1_val <= 100e-12
assert abs(wn_chk - wn_val) / wn_val < 1e-12
assert abs(Q_chk - 1.5) < 1e-12
print("Q5 ALL CHECKS PASSED")
