import sympy as sp

vin, vout, v1, iout = sp.symbols('vin vout v1 iout', real=True)
gm1, gm2, gmb2, rO1, rO2 = sp.symbols('gm1 gm2 gmb2 rO1 rO2', positive=True, real=True)

print("=== P4 (P12.16) Independent Verification ===")

# Fig. 12.84: NMOS cascode (M1 bottom CS, M2 top CG with Vg2=Vb=AC gnd)
# Input: voltage Vin at gate of M1 => Rin = infinity (no DC/low-freq gate current)
# Output: current Iout entering drain of M2.
# Node v1 = drain of M1 = source of M2.
# Small-signal KCL:
#   M1 drain current (flowing from v1 to gnd): id1 = gm1 * vin + v1 / rO1
#   M2 drain current (flowing from vout to v1): id2 = gm2*(-v1) + gmb2*(-v1) + (vout - v1) / rO2
#   Since gate of M2 takes zero current, iout = id2 and id2 = id1.

id1 = gm1 * vin + v1 / rO1
id2 = -(gm2 + gmb2) * v1 + (vout - v1) / rO2

sol_general = sp.solve([sp.Eq(iout, id2), sp.Eq(id2, id1)], (iout, v1))
iout_expr = sp.expand(sp.simplify(sol_general[iout]))

# Extract two-port Norton parameters: iout = Gm * vin + vout / Rout
Gm_general = sp.simplify(sp.diff(iout_expr, vin))
Gout_general = sp.simplify(sp.diff(iout_expr, vout))
Rout_general = sp.simplify(1 / Gout_general)

print("--- General case (including body effect gmb2) ---")
print(f"Rin = oo")
print(f"iout(vin, vout) = ({Gm_general}) * vin + vout / ({Rout_general})")
print(f"Gm (short-circuit transconductance, vout=0) = {Gm_general}")
print(f"Rout (v_in=0) = {sp.factor(Rout_general)} = {sp.expand(Rout_general)}")

# Verify open-circuit voltage gain Av_oc = vout / vin when iout = 0
vout_oc = sp.solve(sp.Eq(iout_expr, 0), vout)[0]
Av_oc = sp.simplify(vout_oc / vin)
print(f"Check: open-circuit voltage gain Av_oc = -Gm * Rout = {sp.factor(Av_oc)}")

# Standard Razavi case neglecting body effect (gmb2 = 0)
Gm_nob = sp.simplify(Gm_general.subs(gmb2, 0))
Rout_nob = sp.simplify(Rout_general.subs(gmb2, 0))
print("\n--- Standard case neglecting body effect (gmb2 = 0) ---")
print(f"Rin  = oo")
print(f"Gm   = {Gm_nob}  (approx gm1 since (1 + gm2*rO2)*rO1 >> rO2)")
print(f"Rout = {sp.expand(Rout_nob)} = (1 + gm2*rO2)*rO1 + rO2  (approx gm2*rO2*rO1)")

# Check identity Gm = gm1 * (Rout - rO2) / Rout
assert sp.simplify(Gm_nob - gm1 * (Rout_nob - rO2) / Rout_nob) == 0
assert sp.simplify(Gm_general - gm1 * (Rout_general - rO2) / Rout_general) == 0
print("Verified identity: Gm = gm1 * (Rout - rO2) / Rout holds exactly!")

# Numerical check
subs_num = {gm1: 2e-3, gm2: 2e-3, gmb2: 0.4e-3, rO1: 50e3, rO2: 50e3}
print("\n--- Numerical sanity check (gm1=gm2=2mS, rO1=rO2=50k) ---")
print(f"Without body effect: Gm = {float(Gm_nob.subs(subs_num))*1e3:.4f} mS (vs gm1=2.0000 mS), Rout = {float(Rout_nob.subs(subs_num))/1e6:.4f} MOhm (approx gm2*rO2*rO1 = 5.0000 MOhm)")
print(f"With gmb2=0.4mS:     Gm = {float(Gm_general.subs(subs_num))*1e3:.4f} mS, Rout = {float(Rout_general.subs(subs_num))/1e6:.4f} MOhm")
