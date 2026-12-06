import sympy as sp

s = sp.Symbol('s', complex=True)
w = sp.Symbol('w', positive=True)
Vin = sp.Symbol('Vin', positive=True)
Vout = sp.Symbol('Vout')
gm1, gmb1, rO1, rO2 = sp.symbols('gm1 gmb1 rO1 rO2', positive=True)
Cgs1, Cgd1, Csb1, Cgd2, Cdb2 = sp.symbols('Cgs1 Cgd1 Csb1 Cgd2 Cdb2', positive=True)

CL = Csb1 + Cgd2 + Cdb2  # Total cap at output node Vout to AC ground

# KCL at Vout (leaving Vout = 0):
# M1 channel current leaving Vout: -gm1*(Vin - Vout) + gmb1*Vout + Vout/rO1
# M2 channel current leaving Vout (Gate=Vb AC GND, Source=GND, Bulk=GND): Vout/rO2
# Cap currents leaving Vout: s*Cgs1*(Vout - Vin) + s*CL*Vout
kcl_out = (
    s * Cgs1 * (Vout - Vin)
    + s * CL * Vout
    + (1 / rO1 + 1 / rO2 + gmb1) * Vout
    - gm1 * (Vin - Vout)
)

Vout_sol = sp.solve(kcl_out, Vout)[0]
Av = sp.simplify(Vout_sol / Vin)
Av0 = sp.simplify(Av.subs(s, 0))

# Input current entering Gate of M1
Iin = s * Cgd1 * Vin + s * Cgs1 * (Vin - Vout_sol)
Yin = sp.cancel(sp.simplify(Iin / Vin))

# Low-frequency (Miller) input capacitance: lim_{s->0} Yin(s)/s
Cin_LF = sp.simplify(sp.limit(Yin / s, s, 0))
Cin_Miller = sp.simplify(Cgd1 + Cgs1 * (1 - Av0))
miller_match = sp.simplify(Cin_LF - Cin_Miller)

# High-frequency limit of effective capacitance: lim_{w->inf} Im(Yin(j*w))/w
Yin_jw = sp.simplify(Yin.subs(s, sp.I * w))
Re_Yin = sp.factor(sp.re(Yin_jw))
Im_Yin = sp.factor(sp.im(Yin_jw))
Cin_w = sp.factor(Im_Yin / w)
Cin_HF = sp.factor(sp.limit(Cin_w, w, sp.oo))

# Rewrite Cin_LF using rop = rO1 || rO2
rop = sp.Symbol('rop', positive=True)
Cin_LF_rop = Cgd1 + Cgs1 * (1 + gmb1 * rop) / (1 + (gm1 + gmb1) * rop)
rop_check = sp.simplify(Cin_LF_rop.subs(rop, rO1 * rO2 / (rO1 + rO2)) - Cin_LF)

# Special case gmb1 = 0
Cin_LF_nob = sp.factor(Cin_LF.subs(gmb1, 0))
Cin_LF_nob_rop = sp.factor(Cin_LF_rop.subs(gmb1, 0))

print("=== P4 (E11.23): Source Follower Input Capacitance (lambda != 0) ===")
print(f"CL (at Vout) = Csb1 + Cgd2 + Cdb2")
print(f"Av(s) = {sp.factor(Av)}")
print(f"DC gain Av0 = {sp.factor(Av0)}")
print(f"Exact Yin(s) = {sp.factor(Yin)}")
print(f"Low-freq Cin = lim_(s->0) Yin(s)/s = {sp.factor(Cin_LF)}")
print(f"Miller formula check residual (Cin_LF - (Cgd1 + Cgs1*(1-Av0))): {miller_match}")
print(f"Cin (using rop = rO1||rO2) = {Cin_LF_rop} (verify residual={rop_check})")
print(f"Cin [gmb1=0] = {Cin_LF_nob}")
print(f"Cin [gmb1=0, using rop] = {Cin_LF_nob_rop}")
print(f"Re{{Yin(jw)}} = {Re_Yin}")
print(f"Ceff(w) = Im{{Yin(jw)}}/w = {Cin_w}")
print(f"High-freq limit Cin(w->inf) = {Cin_HF}")
