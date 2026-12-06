import sympy as sp

s = sp.Symbol('s', complex=True)
Vin = sp.Symbol('Vin')
Rs = sp.Symbol('Rs', positive=True)
gm1, gmb1, gm2 = sp.symbols('gm1 gmb1 gm2', positive=True)
Cgs1, Csb1, Cgd1, Cdb1, Cgs2, Cdb2 = sp.symbols(
    'Cgs1 Csb1 Cgd1 Cdb1 Cgs2 Cdb2', positive=True
)
Vx, Vout = sp.symbols('Vx Vout')

# Node X (Source of M1): Gate=Vb (AC GND), Bulk=AC GND, rO1=inf (lambda=0)
# KCL leaving X:
kcl_x = (Vx - Vin) / Rs + s * (Cgs1 + Csb1) * Vx + (gm1 + gmb1) * Vx

# Node Y (Vout, Drain of M1, Gate=Drain of diode-connected PMOS M2):
# Source of M2 = VDD (AC GND), Bulk of M2 = VDD (AC GND), rO2=inf (lambda=0)
# Current entering Y from M1 drain = (gm1 + gmb1)*Vx? Wait:
# id1 (drain->source) = gm1*vgs1 + gmb1*vbs1 = -(gm1+gmb1)*Vx
# So current leaving Y into M1 drain is -(gm1+gmb1)*Vx.
# Current leaving Y into M2 is gm2*Vout + s*(Cgs2 + Cdb2)*Vout.
# Current leaving Y into M1 caps is s*(Cgd1 + Cdb1)*Vout.
kcl_y = -(gm1 + gmb1) * Vx + gm2 * Vout + s * (Cgd1 + Cdb1 + Cgs2 + Cdb2) * Vout

sol = sp.solve([kcl_x, kcl_y], [Vx, Vout])
H = sp.simplify(sol[Vout] / Vin)
num, den = sp.fraction(sp.factor(H))

poles_s = sp.solve(den, s)
wp1_gen = sp.simplify(-poles_s[0]) if Rs in poles_s[0].free_symbols else sp.simplify(-poles_s[1])
wp2_gen = sp.simplify(-poles_s[1]) if Rs in poles_s[0].free_symbols else sp.simplify(-poles_s[0])

# Ensure deterministic order: wp1 (input), wp2 (output)
Cx = Cgs1 + Csb1
Cy = Cgd1 + Cdb1 + Cgs2 + Cdb2
wp1_expected = (1 + (gm1 + gmb1) * Rs) / (Rs * Cx)
wp2_expected = gm2 / Cy

# Check denominator factorization
den_check = sp.simplify(den - sp.expand((1 + (gm1 + gmb1) * Rs + s * Rs * Cx) * (gm2 + s * Cy)))

# Case without body effect (gmb1 = 0)
gmb1_zero = sp.Symbol('gmb1')
H_no_body = sp.factor(H.subs(gmb1, 0))
wp1_no_body = sp.simplify(wp1_expected.subs(gmb1, 0))
wp2_no_body = sp.simplify(wp2_expected.subs(gmb1, 0))

Av0_gen = sp.simplify(H.subs(s, 0))
Av0_no_body = sp.simplify(H_no_body.subs(s, 0))

print("=== P1 (E11.19): Diode-loaded CG Stage Poles ===")
print(f"H(s) [with gmb1]: {sp.factor(H)}")
print(f"DC gain Av0 [with gmb1]: {Av0_gen}")
print(f"Denominator check residual: {den_check}")
print(f"Solved s-poles [with gmb1]: {poles_s}")
print(f"wp1 (input pole, mag) [with gmb1]: {wp1_expected}")
print(f"wp2 (output pole, mag) [with gmb1]: {wp2_expected}")
print(f"Verify pole1 in den: {sp.simplify(den.subs(s, -wp1_expected))}")
print(f"Verify pole2 in den: {sp.simplify(den.subs(s, -wp2_expected))}")
print("--- Special case gmb1 = 0 (neglecting body effect) ---")
print(f"H(s) [gmb1=0]: {H_no_body}")
print(f"DC gain Av0 [gmb1=0]: {Av0_no_body}")
print(f"wp1 (input pole, mag) [gmb1=0]: {wp1_no_body}")
print(f"wp2 (output pole, mag) [gmb1=0]: {wp2_no_body}")
