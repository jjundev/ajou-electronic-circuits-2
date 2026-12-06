import sympy as sp

s = sp.symbols('s')
gm1, RS, RL, CS, CL = sp.symbols('gm1 RS RL CS CL', positive=True, real=True)

print("=== P5 (E12.09) Independent Verification (Qualitative + Pole/Impedance Proof) ===")

# Compare (A) a piece of wire vs (B) CG unity-gain current buffer (Rin = 1/gm1, Rout = oo, AI = 1)
# Source: current Iin with parallel source resistance RS and parasitic capacitance CS
# Load: RL in parallel with CL

# (A) Piece of wire: source node and load node are the same node
Zp_wire = 1 / (1 / RS + 1 / RL + s * (CS + CL))
ZT_wire = sp.simplify(Zp_wire)  # Vout / Iin
Iout_Iin_wire_dc = sp.simplify((ZT_wire / RL).subs(s, 0))
pole_wire = sp.solve(sp.Eq(sp.denom(ZT_wire), 0), s)[0]
wp_wire = sp.simplify(-pole_wire)

print("\n[A] Direct Wire Connection:")
print(f"  Transimpedance Vout/Iin(s) = {ZT_wire}")
print(f"  DC current transfer Iout/Iin = {Iout_Iin_wire_dc}")
print(f"  Single pole w_p,wire = {wp_wire}")
print(f"  If RS -> oo: w_p,wire = {sp.limit(wp_wire, RS, sp.oo)}")

# (B) CG current buffer: Rin = 1/gm1, AI = 1, Rout = oo
# Input node (source of M1): sees RS || (1/gm1) || (1/(s*CS))
Zin_node = 1 / (1 / RS + gm1 + s * CS)
# Current entering M1 source = gm1 * vs = gm1 * (Iin * Zin_node)
# Since AI = 1 and Rout = oo, all that current enters drain load ZL = RL || (1/(s*CL))
ZL_node = 1 / (1 / RL + s * CL)
ZT_cg = sp.simplify(gm1 * Zin_node * ZL_node)
Iout_Iin_cg_dc = sp.simplify((ZT_cg / RL).subs(s, 0))

poles_cg = sp.solve(sp.Eq(sp.denom(ZT_cg), 0), s)
wp_cg = [sp.simplify(-p) for p in poles_cg]

print("\n[B] Common-Gate Current Buffer (Rin = 1/gm1, Rout = oo, AI = 1):")
print(f"  Transimpedance Vout/Iin(s) = {ZT_cg}")
print(f"  DC current transfer Iout/Iin = {Iout_Iin_cg_dc}")
print(f"  Decoupled poles w_p,CG = {wp_cg}")
print(f"  Input pole (as RS -> oo): w_p,in = {sp.limit((1 / RS + gm1) / CS, RS, sp.oo)}")
print(f"  Output pole: w_p,out = 1 / (RL * CL)")

# Ratio of input pole frequency (CG vs wire when RS -> oo and CL << CS)
wp_wire_ideal = 1 / (RL * CS)
wp_in_cg_ideal = gm1 / CS
boost = sp.simplify(wp_in_cg_ideal / wp_wire_ideal)
print(f"\nPole relocation factor (for CS-dominated node, RS -> oo, CL -> 0): w_p,in(CG) / w_p(wire) = {boost}")

# Numerical illustration
subs_num = {gm1: 10e-3, RS: 100e3, RL: 10e3, CS: 10e-12, CL: 0.5e-12}
print("\n--- Numerical Illustration (gm1=10mS -> Rin=100 Ohm, RS=100k, RL=10k, CS=10pF, CL=0.5pF) ---")
print(f"Wire DC Iout/Iin = {float(Iout_Iin_wire_dc.subs(subs_num)):.4f}, f_p,wire = {float(wp_wire.subs(subs_num))/(2*float(sp.pi)*1e6):.3f} MHz")
print(f"CG   DC Iout/Iin = {float(Iout_Iin_cg_dc.subs(subs_num)):.4f}, f_p,in = {float(((1/RS+gm1)/CS).subs(subs_num))/(2*float(sp.pi)*1e6):.2f} MHz, f_p,out = {float((1/(RL*CL)).subs(subs_num))/(2*float(sp.pi)*1e6):.2f} MHz")
