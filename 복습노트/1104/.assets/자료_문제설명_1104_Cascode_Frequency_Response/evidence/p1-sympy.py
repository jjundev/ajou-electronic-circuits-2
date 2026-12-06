import sympy as sp

s, omega = sp.symbols('s omega', real=False)
w = sp.symbols('w', positive=True, real=True)
gm3, gmb3, ro1, ro2, Cgs3 = sp.symbols('g_m3 g_mb3 r_O1 r_O2 C_GS3', positive=True, real=True)

# 1. Exact small-signal KCL analysis (with body effect g_mb3 as general case, then g_mb3 -> 0)
# Nodes: G (gate of M3 / drain of M1, M2), O (output at source of M3).
# Test source V_t at node O, test current I_t entering node O.
# V_in = 0, V_b = 0, V_DD = 0 (AC ground). M3 has lambda = 0 (r_O3 = oo).
# All capacitances except C_GS3 are ignored.
Vt = sp.symbols('V_t')
VG = sp.symbols('V_G')

# Effective resistance at node G to AC ground: r_O1 || r_O2
RA = (ro1 * ro2) / (ro1 + ro2)

# KCL at node G: VG / RA + (VG - Vt) * s * Cgs3 = 0
kcl_G = sp.Eq(VG / RA + (VG - Vt) * s * Cgs3, 0)
VG_sol = sp.solve(kcl_G, VG)[0]

# KCL at node O (source of M3):
# Current leaving node O through C_GS3: (Vt - VG) * s * Cgs3
# Current leaving node O into M3 channel (source to drain): -(gm3 * (VG - Vt) + gmb3 * (-Vt))
It_general = sp.simplify((Vt - VG_sol) * s * Cgs3 - (gm3 * (VG_sol - Vt) - gmb3 * Vt))
Zout_general = sp.simplify(Vt / It_general)

# Primary model (standard Razavi Ch. 11: body effect neglected, g_mb3 = 0)
Zout_primary = sp.simplify(Zout_general.subs(gmb3, 0))

# Expected simplified closed-form expression
Zout_expected = (1 + s * RA * Cgs3) / (gm3 + s * Cgs3)
diff_primary = sp.simplify(Zout_primary - Zout_expected)
assert diff_primary == 0, f"Mismatch: {diff_primary}"

# Alternative pole-zero form
wz = 1 / (RA * Cgs3)
wp = gm3 / Cgs3
Zout_pz = (1 / gm3) * (1 + s / wz) / (1 + s / wp)
assert sp.simplify(Zout_primary - Zout_pz) == 0

# Active-inductor RLC equivalence: R1 + (R2 || s*L_eq)
R1 = 1 / gm3
R2 = RA - 1 / gm3
Leq = (Cgs3 / gm3) * (RA - 1 / gm3)
Z_rlc = sp.simplify(R1 + (R2 * s * Leq) / (R2 + s * Leq))
assert sp.simplify(Zout_primary - Z_rlc) == 0

# Frequency limits
Z_dc = sp.limit(Zout_primary, s, 0)
Z_inf = sp.limit(Zout_primary, s, sp.oo)

# Numerical sanity check (typical MOSFET values: r_O1=r_O2=20k, gm3=2mS, Cgs3=50fF)
subs_num = {ro1: 20e3, ro2: 20e3, gm3: 2e-3, Cgs3: 50e-15}
RA_num = float(RA.subs(subs_num))
wz_num = float(wz.subs(subs_num))
wp_num = float(wp.subs(subs_num))
Z_dc_num = float(Z_dc.subs(subs_num))
Z_inf_num = float(Z_inf.subs(subs_num))

lines = [
    "=== P1 (E11.24) Output Impedance of CS + Source Follower ===",
    f"R_A = r_O1 || r_O2 = {RA}",
    f"V_G / V_t = {sp.simplify(VG_sol / Vt)}",
    f"Z_out(s) [primary, g_mb3=0] = {sp.factor(Zout_primary)}",
    f"Symbolic verification diff (Zout_primary - Zout_expected) = {diff_primary}",
    f"Zero angular frequency omega_z = {wz}",
    f"Pole angular frequency omega_p = {wp}",
    f"DC limit Z_out(0) = {Z_dc}",
    f"HF limit Z_out(oo) = {Z_inf}",
    f"Active-inductor equivalent: R1 = {R1}, R2 = {sp.simplify(R2)}, L_eq = {sp.simplify(Leq)}",
    f"General expression with body effect (g_mb3 != 0): Z_out(s) = {sp.factor(Zout_general)}",
    "--- Numerical Sanity Check (r_O1=r_O2=20kOhm, gm3=2mS, C_GS3=50fF) ---",
    f"R_A = {RA_num:.2f} Ohm, Z_out(0) = {Z_dc_num:.2f} Ohm, Z_out(oo) = {Z_inf_num:.2f} Ohm",
    f"f_z = {wz_num/(2*3.141592653589793)/1e6:.3f} MHz, f_p = {wp_num/(2*3.141592653589793)/1e9:.3f} GHz",
]

print("\n".join(lines))
