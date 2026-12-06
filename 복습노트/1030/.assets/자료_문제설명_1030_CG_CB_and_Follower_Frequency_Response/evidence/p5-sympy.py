import sympy as sp

s = sp.Symbol('s', complex=True)
w = sp.Symbol('w', positive=True)
Vin, Vout = sp.symbols('Vin Vout')
gm1, gmb1, gm2, rO1, rO2 = sp.symbols('gm1 gmb1 gm2 rO1 rO2', positive=True)
Cgs1 = sp.Symbol('Cgs1', positive=True)

# Only Cgs1 considered, lambda != 0
# M2 is diode-connected NMOS: Source=GND, Bulk=GND (vbs2=0 => gmb2=0), Gate=Drain=Vout
# KCL leaving Vout = 0:
kcl_out = (
    s * Cgs1 * (Vout - Vin)
    + (1 / rO1 + 1 / rO2 + gm2 + gmb1) * Vout
    - gm1 * (Vin - Vout)
)

Vout_sol = sp.solve(kcl_out, Vout)[0]
Av = sp.factor(Vout_sol / Vin)
Av0 = sp.simplify(Av.subs(s, 0))

# Input current entering Gate of M1 (Cgd1 = 0)
Iin = s * Cgs1 * (Vin - Vout_sol)
Yin = sp.factor(Iin / Vin)
Zin = sp.simplify(1 / Yin)

# Low-frequency (Miller) input capacitance: lim_{s->0} Yin(s)/s = Cgs1*(1 - Av0)
Cin_LF = sp.factor(sp.limit(Yin / s, s, 0))
Cin_Miller = sp.simplify(Cgs1 * (1 - Av0))
miller_match = sp.simplify(Cin_LF - Cin_Miller)

# Series RC decomposition of Zin(s) = R_ser + 1/(s * C_ser)
G_load = gmb1 + gm2 + 1/rO1 + 1/rO2
R_ser_expected = 1 / G_load
C_ser_expected = Cin_LF
Zin_check = sp.simplify(Zin - (R_ser_expected + 1 / (s * C_ser_expected)))

# Re and Im parts of Yin(j*w)
Yin_jw = Yin.subs(s, sp.I * w)
Re_Yin = sp.factor(sp.re(Yin_jw))
Ceff_w = sp.factor(sp.im(Yin_jw) / w)

# Neglecting body effect (gmb1 = 0)
Cin_LF_nob = sp.factor(Cin_LF.subs(gmb1, 0))
R_ser_nob = sp.factor(R_ser_expected.subs(gmb1, 0))
Yin_nob = sp.factor(Yin.subs(gmb1, 0))

print("=== P5 (P11.47): Diode-loaded Source Follower Cin (only Cgs1, lambda != 0) ===")
print(f"Av(s) = {Av}")
print(f"DC gain Av0 = {sp.factor(Av0)}")
print(f"Exact Yin(s) = {Yin}")
print(f"Exact Zin(s) = {sp.factor(Zin)}")
print(f"Series RC check residual (Zin - (R_ser + 1/(s*C_ser))): {Zin_check}")
print(f"R_ser = {sp.factor(R_ser_expected)}")
print(f"C_in (LF / Miller / C_ser) [with gmb1] = {Cin_LF}")
print(f"Miller formula check residual: {miller_match}")
print(f"Re{{Yin(jw)}} = {Re_Yin}")
print(f"Ceff(w) = Im{{Yin(jw)}}/w = {Ceff_w}")
print("--- Special case gmb1 = 0 (neglecting body effect) ---")
print(f"Yin(s) [gmb1=0] = {Yin_nob}")
print(f"R_ser [gmb1=0] = {R_ser_nob}")
print(f"C_in [gmb1=0] = {Cin_LF_nob}")
