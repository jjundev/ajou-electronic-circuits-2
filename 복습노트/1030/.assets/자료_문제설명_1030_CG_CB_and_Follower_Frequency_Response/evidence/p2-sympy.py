import sympy as sp

s = sp.Symbol('s', complex=True)
Vin, Vx, Vout = sp.symbols('Vin Vx Vout')
Rs, rO2 = sp.symbols('Rs rO2', positive=True)
gm1, gmb1, gm2, gmb2 = sp.symbols('gm1 gmb1 gm2 gmb2', positive=True)
Cgs1, Csb1, Cgd1, Cdb1 = sp.symbols('Cgs1 Csb1 Cgd1 Cdb1', positive=True)
Cgs2, Csb2, Cgd2, Cdb2 = sp.symbols('Cgs2 Csb2 Cgd2 Cdb2', positive=True)

# Common input node X for all three circuits (lambda1 = 0 => rO1 = inf => unilateral)
kcl_x = (Vx - Vin) / Rs + s * (Cgs1 + Csb1) * Vx + (gm1 + gmb1) * Vx

# (a) M2 is NMOS: Drain=VDD(AC GND), Gate=VDD(AC GND), Source=Vout, Bulk=AC GND
# Current leaving Vout into M2: (gm2 + gmb2 + 1/rO2)*Vout + s*(Cgs2 + Csb2)*Vout
kcl_ya = -(gm1 + gmb1) * Vx + (gm2 + gmb2 + 1/rO2) * Vout + s * (Cgd1 + Cdb1 + Cgs2 + Csb2) * Vout
sol_a = sp.solve([kcl_x, kcl_ya], [Vx, Vout])
Ha = sp.factor(sol_a[Vout] / Vin)

# (b) M2 is PMOS current source: Source=VDD(AC GND), Gate=Vb(AC GND), Drain=Vout, Bulk=VDD(AC GND)
# vsg2=0, vsb2=0 => current leaving Vout into M2: (1/rO2)*Vout + s*(Cgd2 + Cdb2)*Vout
kcl_yb = -(gm1 + gmb1) * Vx + (1/rO2) * Vout + s * (Cgd1 + Cdb1 + Cgd2 + Cdb2) * Vout
sol_b = sp.solve([kcl_x, kcl_yb], [Vx, Vout])
Hb = sp.factor(sol_b[Vout] / Vin)

# (c) Ideal current source + diode-connected NMOS M2: Source=GND, Bulk=GND, Gate=Drain=Vout
# vbs2=0 => gmb2=0; current leaving Vout into M2: (gm2 + 1/rO2)*Vout + s*(Cgs2 + Cdb2)*Vout
kcl_yc = -(gm1 + gmb1) * Vx + (gm2 + 1/rO2) * Vout + s * (Cgd1 + Cdb1 + Cgs2 + Cdb2) * Vout
sol_c = sp.solve([kcl_x, kcl_yc], [Vx, Vout])
Hc = sp.factor(sol_c[Vout] / Vin)

print("=== P2 (P11.46): Transfer Functions of CG Stages ===")
for label, H in [('(a)', Ha), ('(b)', Hb), ('(c)', Hc)]:
    Av0 = sp.simplify(H.subs(s, 0))
    num, den = sp.fraction(H)
    poles = sp.solve(den, s)
    H_nob = sp.factor(H.subs({gmb1: 0, gmb2: 0}))
    Av0_nob = sp.simplify(H_nob.subs(s, 0))
    poles_nob = sp.solve(sp.fraction(H_nob)[1], s)
    print(f"\n--- Circuit {label} ---")
    print(f"H(s) [with body effect]: {H}")
    print(f"Av0 [with body effect]: {Av0}")
    print(f"Poles [with body effect]: {poles}")
    print(f"H(s) [gmb1=gmb2=0]: {H_nob}")
    print(f"Av0 [gmb1=gmb2=0]: {Av0_nob}")
    print(f"Poles [gmb1=gmb2=0]: {poles_nob}")
