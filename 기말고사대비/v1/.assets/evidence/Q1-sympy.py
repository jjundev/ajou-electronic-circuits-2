#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q1 (Ch 11+10)."""
import math
import sympy as sp

print("=== Q1(1): MOS Cascode W2 = 2*W1 (X11.25 standalone) ===")
R_S = sp.Rational(200)
R_L = sp.Rational(2000)
gm1 = sp.Rational(1, 150)
gm2 = sp.Rational(1, 100)
C_GS1, C_GD1, C_DB1 = sp.Rational(250, 10**15), sp.Rational(80, 10**15), sp.Rational(100, 10**15)
C_GS2, C_GD2, C_DB2, C_SB2 = 2 * C_GS1, 2 * C_GD1, 2 * C_DB1, 2 * C_DB1

Av_XY = -gm1 / gm2
C_X = C_GS1 + (1 - Av_XY) * C_GD1
C_Y = C_DB1 + C_GS2 + C_SB2 + (1 - 1 / Av_XY) * C_GD1
C_out = C_DB2 + C_GD2

f_pX = 1 / (2 * sp.pi * R_S * C_X)
f_pY = gm2 / (2 * sp.pi * C_Y)
f_pout = 1 / (2 * sp.pi * R_L * C_out)
Av0 = -gm1 * R_L
Av0_dB = 20 * math.log10(abs(float(Av0)))

print(f"Av_XY  = {Av_XY} ({float(Av_XY):.4f})")
print(f"C_X    = {float(C_X)*1e15:.2f} fF -> f_pX   = {float(f_pX)/1e9:.4f} GHz")
print(f"C_Y    = {float(C_Y)*1e15:.2f} fF -> f_pY   = {float(f_pY)/1e9:.4f} GHz")
print(f"C_out  = {float(C_out)*1e15:.2f} fF -> f_pout = {float(f_pout)/1e6:.2f} MHz")
print(f"|Av0|  = {abs(Av0)} ({float(abs(Av0)):.2f} V/V, {Av0_dB:.2f} dB)")
print(f"Ratio vs CS (264 MHz): {float(f_pout)/264e6:.3f}, vs std cascode (442 MHz): {float(f_pout)/442e6:.3f}")

assert abs(float(C_X) * 1e15 - 383.3333) < 0.01
assert abs(float(C_Y) * 1e15 - 1000.0) < 1e-6
assert abs(float(C_out) * 1e15 - 360.0) < 1e-6
assert abs(float(f_pX) / 1e9 - 2.08) < 0.01
assert abs(float(f_pY) / 1e9 - 1.59) < 0.01
assert abs(float(f_pout) / 1e6 - 221.05) < 0.1

print("\n=== Q1(2): BJT Active-Load Differential Pair (V_A < inf) ===")
s = sp.Symbol('s')
RB, rpi1, rpi3, gm1_s, gm3_s, ro1, ro3, ro5 = sp.symbols(
    'R_B r_pi1 r_pi3 g_m1 g_m3 r_O1 r_O3 r_O5', positive=True
)
Cpi1, Cmu1, CCS1, Cpi3, CCS3, Cmu5, CCS5 = sp.symbols(
    'C_pi1 C_mu1 C_CS1 C_pi3 C_CS3 C_mu5 C_CS5', positive=True
)

# Differential half-circuit: emitter of Q1 is virtual ground
# Output conductance: 1/ro1 + 1/ro5 + 1/ro3 + 1/rpi3 + gm3
G_out = 1 / ro1 + 1 / ro5 + 1 / ro3 + 1 / rpi3 + gm3_s
R_out = 1 / G_out

# Low-frequency voltage gain (half-circuit v_out1 / v_in1 = differential V_out / V_in)
v_b1_ratio = rpi1 / (RB + rpi1)
Av_B1 = -gm1_s * R_out
Av0_diff = v_b1_ratio * Av_B1
beta1 = gm1_s * rpi1
Av0_reflected = -R_out / (1 / gm1_s + RB / beta1)
assert sp.simplify(Av0_diff - Av0_reflected) == 0

# Miller decomposition across C_mu1 (between B1 and out1, gain = Av_B1)
R_in_node = RB * rpi1 / (RB + rpi1)
C_in = Cpi1 + (1 - Av_B1) * Cmu1
C_out_node = CCS1 + (1 - 1 / Av_B1) * Cmu1 + Cpi3 + CCS3 + Cmu5 + CCS5
wp_in = 1 / (R_in_node * C_in)
wp_out = 1 / (R_out * C_out_node)
H_miller = Av0_diff / ((1 + s / wp_in) * (1 + s / wp_out))

# Verify exact 2-node KCL at DC (s=0) matches Av0_diff
v_in_h, v_b1, v_o1 = sp.symbols('v_in_h v_b1 v_o1')
eq1 = (v_b1 - v_in_h) / RB + v_b1 / rpi1 + s * Cpi1 * v_b1 + s * Cmu1 * (v_b1 - v_o1)
eq2 = gm1_s * v_b1 + v_o1 * (G_out + s * (CCS1 + Cpi3 + CCS3 + Cmu5 + CCS5)) + s * Cmu1 * (v_o1 - v_b1)
sol = sp.solve([eq1, eq2], [v_b1, v_o1])
H_exact = sp.simplify(sol[v_o1] / v_in_h)

assert sp.simplify(H_exact.subs(s, 0) - H_miller.subs(s, 0)) == 0
# Also check coefficient of s in denominator matches open-circuit time constants (OCTCs)!
num_ex, den_ex = sp.fraction(sp.together(H_exact))
den_ex_norm = sp.expand(den_ex / den_ex.subs(s, 0))
b1_exact = sp.simplify(den_ex_norm.coeff(s, 1))
b1_miller = sp.simplify(1 / wp_in + 1 / wp_out)
# Difference between Miller b1 and exact b1 should ONLY be the RHP-zero / Miller output factor difference:
diff_b1 = sp.simplify(b1_miller - b1_exact)
print("DC gain exact == Miller: PASS")
print(f"Av0 = {Av0_diff}")
print(f"b1_miller - b1_exact = {diff_b1}")
# Check exact b1 = R_in*(Cpi1 + Cmu1*(1+gm1*R_out)) + R_out*(C_out_no_miller + Cmu1)
b1_octc = R_in_node * (Cpi1 + Cmu1 * (1 + gm1_s * R_out)) + R_out * (CCS1 + Cpi3 + CCS3 + Cmu5 + CCS5 + Cmu1)
assert sp.simplify(b1_exact - b1_octc) == 0
print("Exact b1 == OCTC: PASS")
print("Q1 ALL CHECKS PASSED")
