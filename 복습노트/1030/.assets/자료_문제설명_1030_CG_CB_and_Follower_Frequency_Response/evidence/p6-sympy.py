import sympy as sp

s = sp.Symbol('s', complex=True)
Vin, Vout = sp.symbols('Vin Vout')
gm, RL, Cpi, Cmu = sp.symbols('gm RL Cpi Cmu', positive=True)

# Emitter follower: VA = inf => rO = inf, high beta => r_pi -> inf
# KCL leaving Vout (Emitter):
kcl_out = s * Cpi * (Vout - Vin) + Vout / RL - gm * (Vin - Vout)
Vout_sol = sp.solve(kcl_out, Vout)[0]
Av = sp.factor(Vout_sol / Vin)
Av0 = sp.simplify(Av.subs(s, 0))

Iin = s * Cmu * Vin + s * Cpi * (Vin - Vout_sol)
Yin = sp.factor(Iin / Vin)

# Low-frequency (Miller) input capacitance
Cin_LF = sp.factor(sp.limit(Yin / s, s, 0))
Cin_Miller = sp.simplify(Cmu + Cpi * (1 - Av0))
miller_match = sp.simplify(Cin_LF - Cin_Miller)

# Numerical values (VT = 26 mV standard)
VT_val = sp.Rational(26, 1000)
Ic_val = sp.Rational(1, 1000)
gm_val = Ic_val / VT_val  # 1/26 S
Cmu_val = sp.Rational(10, 10**15)
Cpi_val = sp.Rational(100, 10**15)
Cin_target = sp.Rational(50, 10**15)

Cin_eq = Cin_LF.subs({gm: gm_val, Cmu: Cmu_val, Cpi: Cpi_val})
RL_min = sp.solve(sp.Eq(Cin_eq, Cin_target), RL)[0]
Cin_at_RLmin = Cin_eq.subs(RL, RL_min)
residual = abs(float((Cin_at_RLmin - Cin_target).evalf()))

# Sensitivities: VT = 25 mV and finite beta = 100
RL_min_25 = sp.solve(sp.Eq(Cin_LF.subs({gm: sp.Rational(1, 25), Cmu: Cmu_val, Cpi: Cpi_val}), Cin_target), RL)[0]

# Finite beta model: include r_pi = beta / gm in KCL and Iin
beta = sp.Integer(100)
rpi = beta / gm_val
kcl_out_b = s * Cpi_val * (Vout - Vin) + (Vout - Vin) / rpi + Vout / RL - gm_val * (Vin - Vout)
Vout_b = sp.solve(kcl_out_b, Vout)[0]
Iin_b = s * Cmu_val * Vin + (s * Cpi_val + 1 / rpi) * (Vin - Vout_b)
Yin_b = sp.simplify(Iin_b / Vin)
# Effective low-freq capacitance coefficient of s in Yin_b: d(Yin_b)/ds|_{s=0}
Cin_b_coeff = sp.simplify(sp.diff(Yin_b, s).subs(s, 0))
RL_min_b100 = sp.solve(sp.Eq(Cin_b_coeff, Cin_target), RL)[0]

print("=== P6 (P11.56): Emitter Follower Design for Cin < 50 fF ===")
print(f"Av(s) = {Av}")
print(f"Av0 = {Av0}")
print(f"Exact Yin(s) = {Yin}")
print(f"Cin (low-freq / Miller) = {Cin_LF}")
print(f"Miller formula check residual: {miller_match}")
print(f"\n--- Standard Razavi Parameters (VT = 26 mV, beta -> inf) ---")
print(f"gm = {float(gm_val.evalf())*1e3:.6f} mS (1/gm = {1/float(gm_val.evalf()):.4f} Ohm)")
print(f"Exact minimum tolerable RL = {RL_min} Ohm (= {float(RL_min.evalf()):.6f} Ohm)")
print(f"Cin at RL={RL_min}: {float(Cin_at_RLmin.evalf())*1e15:.6f} fF")
print(f"Residual |Cin - 50 fF| = {residual:.3e}")
print(f"\n--- Sensitivities ---")
print(f"VT = 25 mV: RL_min = {RL_min_25} Ohm (= {float(RL_min_25.evalf()):.6f} Ohm)")
print(f"beta = 100 (VT = 26 mV): Cin_coeff(s->0) = {sp.factor(Cin_b_coeff)}")
print(f"beta = 100 (VT = 26 mV): RL_min = {float(RL_min_b100.evalf()):.6f} Ohm")
