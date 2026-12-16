#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q4 (Ch 15, Tow-Thomas BPF derivation + 3-param design)."""
import math
import sympy as sp

s = sp.Symbol('s')
R1, R2, R3, R4, C1, C2 = sp.symbols('R_1 R_2 R_3 R_4 C_1 C_2', positive=True)
Vin, Vout, VY, VX = sp.symbols('V_in V_out V_Y V_X')

# Ideal op-amp equations (virtual grounds at both inverting inputs)
# Op-amp 1: Vin/R1 + Vout/R3 + s*C1*Vout + VX/R4 = 0
# Op-amp 2: Vout/R2 + s*C2*VY = 0
# Inverter: VX = -VY
eq1 = Vin / R1 + Vout / R3 + s * C1 * Vout + VX / R4
eq2 = Vout / R2 + s * C2 * VY
eq3 = VX + VY
sol = sp.solve([eq1, eq2, eq3], [Vout, VY, VX])

H_BP = sp.simplify(sol[Vout] / Vin)
H_LP = sp.simplify(sol[VY] / Vin)

# Expected canonical form
H_BP_exp = (-s / (R1 * C1)) / (s**2 + s / (R3 * C1) + 1 / (R2 * R4 * C1 * C2))
H_LP_exp = (1 / (R1 * R2 * C1 * C2)) / (s**2 + s / (R3 * C1) + 1 / (R2 * R4 * C1 * C2))
assert sp.simplify(H_BP - H_BP_exp) == 0
assert sp.simplify(H_LP - H_LP_exp) == 0
print("H_BP symbolic match: PASS")
print("H_LP symbolic match: PASS")

# Check parameters
wn = 1 / sp.sqrt(R2 * R4 * C1 * C2)
BW = 1 / (R3 * C1)
Q = sp.simplify(wn / BW)
peak_BP = sp.simplify(sp.Abs(H_BP.subs(s, sp.I * wn)))
dc_LP = sp.simplify(H_LP.subs(s, 0))
assert sp.simplify(peak_BP - R3 / R1) == 0
assert sp.simplify(dc_LP - R4 / R1) == 0
print(f"wn = {wn}, BW = {BW}, Q = {Q}, |H_BP(j*wn)| = {peak_BP}, H_LP(0) = {dc_LP}")

# === Numerical design (Q4(2)) ===
# f_n = 10 MHz, BW_f = 2 MHz (Q = 5), |H_BP(j*wn)| = 2, C1 = C2 = 10 pF, R2 = R4
fn_val = 10e6
BWf_val = 2e6
Q_val = fn_val / BWf_val
gain_val = 2.0
C_val = 10e-12

wn_val = 2 * math.pi * fn_val
BW_val = 2 * math.pi * BWf_val

R2_val = 1 / (wn_val * C_val)
R4_val = R2_val
R3_val = 1 / (BW_val * C_val)
R1_val = R3_val / gain_val
H_LP_dc_val = R4_val / R1_val

print("\n=== Q4(2) Numerical Design ===")
print(f"R2 = R4 = {R2_val:.2f} ohm ({R2_val/1e3:.2f} kOhm)")
print(f"R3      = {R3_val:.2f} ohm ({R3_val/1e3:.2f} kOhm)")
print(f"R1      = {R1_val:.2f} ohm ({R1_val/1e3:.2f} kOhm)")
print(f"Q       = {Q_val:.2f}")
print(f"H_LP(0) = R4/R1 = {H_LP_dc_val:.4f}")

# Substitute back into H_BP and verify peak gain and -3 dB frequencies!
sub_d = {R1: R1_val, R2: R2_val, R3: R3_val, R4: R4_val, C1: C_val, C2: C_val}
mag_at_fn = abs(complex(H_BP.subs(sub_d).subs(s, 1j * wn_val)))
# Exact -3dB frequencies: f_2 - f_1 = BW_f, f_1 * f_2 = fn^2
f1 = (-BWf_val + math.sqrt(BWf_val**2 + 4 * fn_val**2)) / 2
f2 = (BWf_val + math.sqrt(BWf_val**2 + 4 * fn_val**2)) / 2
mag_at_f1 = abs(complex(H_BP.subs(sub_d).subs(s, 1j * 2 * math.pi * f1)))
mag_at_f2 = abs(complex(H_BP.subs(sub_d).subs(s, 1j * 2 * math.pi * f2)))
assert abs(mag_at_fn - 2.0) < 1e-12
assert abs(mag_at_f1 - 2.0 / math.sqrt(2)) < 1e-12
assert abs(mag_at_f2 - 2.0 / math.sqrt(2)) < 1e-12
assert abs(H_LP_dc_val - 0.4) < 1e-12
print(f"Verified |H_BP(f_n)| = {mag_at_fn:.6f}, |H_BP(f1={f1/1e6:.3f}MHz)| = {mag_at_f1:.6f}, |H_BP(f2={f2/1e6:.3f}MHz)| = {mag_at_f2:.6f}")
print("Q4 ALL CHECKS PASSED")
