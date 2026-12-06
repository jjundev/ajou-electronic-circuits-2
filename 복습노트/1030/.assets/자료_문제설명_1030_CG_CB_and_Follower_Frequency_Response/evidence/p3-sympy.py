import sympy as sp

s, w = sp.symbols('s w', real=True)
s_c = sp.Symbol('s_c', complex=True)
Vin, Vx, Vout = sp.symbols('Vin Vx Vout')
Rs, Rc, gm, Cpi, Cmu, Ccs = sp.symbols('Rs Rc gm Cpi Cmu Ccs', positive=True)

# KCL for CB stage (VA = inf => rO = inf, high beta => r_pi -> inf)
kcl_x = (Vx - Vin) / Rs + s_c * Cpi * Vx + gm * Vx
kcl_y = -gm * Vx + Vout / Rc + s_c * (Cmu + Ccs) * Vout

sol = sp.solve([kcl_x, kcl_y], [Vx, Vout])
H = sp.factor(sol[Vout] / Vin)
Av0 = sp.simplify(H.subs(s_c, 0))
num, den = sp.fraction(H)
poles = sp.solve(den, s_c)

wp1_sym = (1 + gm * Rs) / (Rs * Cpi)
wp2_sym = 1 / (Rc * (Cmu + Ccs))

# Verify normalized H(s) = Av0 / ((1 + s/wp1)*(1 + s/wp2))
H_norm_check = sp.simplify(H - Av0 / ((1 + s_c / wp1_sym) * (1 + s_c / wp2_sym)))

# Numerical design values (VT = 26 mV standard in Razavi)
VT_val = sp.Rational(26, 1000)
Ic_val = sp.Rational(1, 1000)
gm_val = Ic_val / VT_val  # 1/26 S
Rs_val = sp.Integer(50)
Cpi_val = sp.Rational(20, 10**15)
Cmu_val = sp.Rational(5, 10**15)
Ccs_val = sp.Rational(20, 10**15)
f3db_val = sp.Integer(10) * 10**9
w3db_val = 2 * sp.pi * f3db_val

wp1_num = float(wp1_sym.subs({gm: gm_val, Rs: Rs_val, Cpi: Cpi_val}).evalf())
fp1_num = wp1_num / (2 * float(sp.pi.evalf()))

# Exact 2-pole -3dB equation: (1 + (w3db/wp1)^2) * (1 + (w3db/wp2)^2) = 2
wp2_req = sp.sqrt(w3db_val**2 / (2 / (1 + (w3db_val / wp1_sym.subs({gm: gm_val, Rs: Rs_val, Cpi: Cpi_val}))**2) - 1))
Rc_max_exact = 1 / (wp2_req * (Cmu_val + Ccs_val))
Av0_max_exact = (gm_val * Rc_max_exact) / (1 + gm_val * Rs_val)
Av0_max_dB = 20 * sp.log(Av0_max_exact, 10)

Rc_val_f = float(Rc_max_exact.evalf())
Av0_val_f = float(Av0_max_exact.evalf())
Av0_dB_f = float(Av0_max_dB.evalf())

# Residual check of |H(j*w3db)/H(0)|^2 - 1/2
H_num = H.subs({gm: gm_val, Rs: Rs_val, Cpi: Cpi_val, Cmu: Cmu_val, Ccs: Ccs_val, Rc: Rc_max_exact})
Av0_num = Av0.subs({gm: gm_val, Rs: Rs_val, Rc: Rc_max_exact})
H_jw = H_num.subs(s_c, sp.I * w3db_val)
mag_sq_ratio = abs(complex(H_jw.evalf()) / complex(Av0_num.evalf()))**2
residual = abs(mag_sq_ratio - 0.5)

# Sensitivity 1: OCTC approximation (1/wp1 + 1/wp2 = 1/w3db)
wp2_octc = 1 / (1 / float(w3db_val.evalf()) - 1 / wp1_num)
Rc_octc = 1 / (wp2_octc * float((Cmu_val + Ccs_val).evalf()))
Av0_octc = float((gm_val / (1 + gm_val * Rs_val)).evalf()) * Rc_octc

# Sensitivity 2: Neglecting input pole completely (wp2 = w3db)
Rc_op_only = 1 / (float(w3db_val.evalf()) * float((Cmu_val + Ccs_val).evalf()))
Av0_op_only = float((gm_val / (1 + gm_val * Rs_val)).evalf()) * Rc_op_only

# Sensitivity 3: VT = 25 mV
gm_25 = 1e-3 / 0.025
wp1_25 = (1 / 50 + gm_25) / 20e-15
w3db_f = float(w3db_val.evalf())
wp2_25 = w3db_f / (2 / (1 + (w3db_f / wp1_25)**2) - 1)**0.5
Rc_25 = 1 / (wp2_25 * 25e-15)
Av0_25 = gm_25 * Rc_25 / (1 + gm_25 * 50)

# Sensitivity 4: finite beta = 100 (r_pi = beta / gm)
beta = 100.0
gm_26 = float(gm_val.evalf())
rpi = beta / gm_26
wp1_b100 = (1/50 + gm_26 + 1/rpi) / 20e-15
wp2_b100 = w3db_f / (2 / (1 + (w3db_f / wp1_b100)**2) - 1)**0.5
Rc_b100 = 1 / (wp2_b100 * 25e-15)
Av0_b100 = gm_26 * Rc_b100 / (1 + (gm_26 + 1/rpi) * 50)

print("=== P3 (P11.55): 10 GHz CB Stage Design ===")
print(f"Symbolic H(s): {H}")
print(f"Normalized form check residual: {H_norm_check}")
print(f"Symbolic Av0: {Av0}")
print(f"wp1: {wp1_sym}, wp2: {wp2_sym}")
print(f"\n--- Standard Razavi Parameters (VT = 26 mV, beta -> inf) ---")
print(f"gm = {float(gm_val.evalf())*1e3:.6f} mS (1/gm = {1/float(gm_val.evalf()):.4f} Ohm)")
print(f"Input pole fp1 = {fp1_num/1e9:.4f} GHz (wp1 = {wp1_num:.6e} rad/s)")
print(f"Output pole fp2 = {float(wp2_req.evalf())/(2*float(sp.pi.evalf()))/1e9:.6f} GHz")
print(f"Maximum allowable RC (exact 2-pole) = {Rc_val_f:.6f} Ohm")
print(f"Maximum achievable gain Av0 = {Av0_val_f:.6f} ({Av0_dB_f:.4f} dB)")
print(f"|H(jw3db)/H(0)|^2 = {mag_sq_ratio:.15f}, residual = {residual:.3e}")
print(f"\n--- Comparisons / Sensitivities ---")
print(f"Output-pole only (wp2=w3db): RC = {Rc_op_only:.6f} Ohm, Av0 = {Av0_op_only:.6f}")
print(f"OCTC approx (tau1+tau2=1/w3db): RC = {Rc_octc:.6f} Ohm, Av0 = {Av0_octc:.6f}")
print(f"VT = 25 mV (exact 2-pole): RC = {Rc_25:.6f} Ohm, Av0 = {Av0_25:.6f}")
print(f"beta = 100, VT = 26 mV: RC = {Rc_b100:.6f} Ohm, Av0 = {Av0_b100:.6f}")
