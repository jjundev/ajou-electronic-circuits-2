import sympy as sp

s = sp.symbols('s')
RS, RD, Rp = sp.symbols('R_S R_D R_p', positive=True, real=True)
gm1, gm2 = sp.symbols('g_m1 g_m2', positive=True, real=True)
Cgs1, Cgd1, Cdb1, Csb2, Cgs2, Cgd2, Cdb2 = sp.symbols(
    'C_GS1 C_GD1 C_DB1 C_SB2 C_GS2 C_GD2 C_DB2', positive=True, real=True
)

# 1. Miller's theorem derivation
# Looking into source of M2 (lambda=0, r_O2=oo): R_s2 = 1/g_m2
# Total resistance at intermediate node X (drain of M1, source of M2): R_X = R_p || (1/g_m2)
RX = Rp / (1 + gm2 * Rp)

# Low-frequency voltage gain across C_GD1: A_v1 = V_X / V_G1
Av1 = -gm1 * RX

# Miller capacitances
Cin_miller = Cgs1 + (1 - Av1) * Cgd1
CX_miller = Cdb1 + Csb2 + Cgs2 + (1 - 1 / Av1) * Cgd1
Cout = Cdb2 + Cgd2

# Three poles via Miller's theorem
wp1_miller = sp.simplify(1 / (RS * Cin_miller))
wp2_miller = sp.simplify(1 / (RX * CX_miller))
wp3_miller = sp.simplify(1 / (RD * Cout))

# Verify algebraic expansion of wp2 denominator
RX_CX_expanded = sp.simplify(RX * CX_miller)
RX_CX_expected = RX * (Cdb1 + Csb2 + Cgs2 + Cgd1) + Cgd1 / gm1
assert sp.simplify(RX_CX_expanded - RX_CX_expected) == 0

# 2. Exact 3-node small-signal KCL equations (without Miller approximation)
Vin, VG1, VX, Vout = sp.symbols('V_in V_G1 V_X V_out')
CX0 = Cdb1 + Csb2 + Cgs2

# Node G1: (VG1 - Vin)/RS + VG1*s*Cgs1 + (VG1 - VX)*s*Cgd1 = 0
kcl_G1 = sp.Eq((VG1 - Vin) / RS + VG1 * s * Cgs1 + (VG1 - VX) * s * Cgd1, 0)
# Node X: gm1*VG1 + VX*(1/Rp + gm2 + s*CX0) + (VX - VG1)*s*Cgd1 = 0
kcl_X = sp.Eq(gm1 * VG1 + VX * (1 / Rp + gm2 + s * CX0) + (VX - VG1) * s * Cgd1, 0)
# Node out: -gm2*VX + Vout*(1/RD + s*Cout) = 0  (since i_d2 = g_m2 * (-V_X) leaves node out? Wait:
# V_gs2 = -V_X, so i_d2 flowing from drain (out) to source (X) is g_m2*(-V_X).
# KCL at out: i_d2 + Vout*(1/RD + s*Cout) = 0 => -gm2*VX + Vout*(1/RD + s*Cout) = 0)
kcl_out = sp.Eq(-gm2 * VX + Vout * (1 / RD + s * Cout), 0)

sol = sp.solve([kcl_G1, kcl_X, kcl_out], [VG1, VX, Vout])
H_exact = sp.simplify(sol[Vout] / Vin)
Av0_exact = sp.simplify(H_exact.subs(s, 0))
Av0_expected = -gm1 * RD * (gm2 * Rp) / (1 + gm2 * Rp)
assert sp.simplify(Av0_exact - Av0_expected) == 0

# Separate denominator into output factor (1 + s*RD*Cout) and coupled G1-X quadratic D12(s)
num_H, den_H = sp.fraction(sp.factor(H_exact))
# Normalize D12(s) so constant term is 1
den_12 = sp.simplify(den_H / (1 + s * RD * Cout))
den_12_poly = sp.Poly(sp.expand(den_12), s)
c0 = den_12_poly.eval(0)
b1_exact = sp.simplify(den_12_poly.nth(1) / c0)
b2_exact = sp.simplify(den_12_poly.nth(2) / c0)

# Verify exact OCTC b1: R_S*C_GS1 + R_X*C_X0 + (R_S + R_X + g_m1*R_S*R_X)*C_GD1
b1_octc = sp.simplify(RS * Cgs1 + RX * CX0 + (RS + RX + gm1 * RS * RX) * Cgd1)
assert sp.simplify(b1_exact - b1_octc) == 0

# Compare with sum of Miller time constants: 1/wp1 + 1/wp2 = b1_exact + C_GD1/g_m1
sum_tau_miller = sp.simplify(1 / wp1_miller + 1 / wp2_miller)
diff_tau = sp.simplify(sum_tau_miller - b1_exact)
assert sp.simplify(diff_tau - Cgd1 / gm1) == 0

# Numerical comparison (typical 0.18um cascode with parasitic Rp)
subs_num = {
    RS: 500.0, RD: 1500.0, Rp: 1000.0,
    gm1: 5e-3, gm2: 5e-3,
    Cgs1: 60e-15, Cgd1: 10e-15, Cdb1: 15e-15,
    Csb2: 15e-15, Cgs2: 60e-15, Cgd2: 10e-15, Cdb2: 15e-15,
}
wp1_m_v = float(wp1_miller.subs(subs_num))
wp2_m_v = float(wp2_miller.subs(subs_num))
wp3_m_v = float(wp3_miller.subs(subs_num))

b1_v = float(b1_exact.subs(subs_num))
b2_v = float(b2_exact.subs(subs_num))
# Solve 1 + b1*s + b2*s^2 = 0
roots = sp.solve(1 + b1_v * s + b2_v * s**2, s)
exact_w12 = sorted([-float(r) for r in roots])

lines = [
    "=== P3 (P11.50) MOS Cascode Poles with Parasitic R_p via Miller's Theorem ===",
    f"R_X = R_p || (1/g_m2) = {RX}",
    f"Low-freq stage-1 gain A_v1 = V_X / V_G1 = {Av1}",
    f"C_in (Miller) = {Cin_miller}",
    f"C_X  (Miller) = {CX_miller}",
    f"C_out = {Cout}",
    f"omega_p1 (input, Miller) = {wp1_miller}",
    f"omega_p2 (node X, Miller) = {wp2_miller}",
    f"  [Note: R_X * C_X = {RX_CX_expected}]",
    f"omega_p3 (output, exact)  = {wp3_miller}",
    f"DC voltage gain A_v0 = {Av0_exact}",
    f"Exact G1-X OCTC b1 = {b1_exact}",
    f"Miller (1/wp1 + 1/wp2) - Exact b1 = {diff_tau}",
    "--- Numerical Cross-check (RS=500, RD=1.5k, Rp=1k, gm1=gm2=5mS, Cgs=60fF, Cgd=10fF, Cdb=Csb=15fF) ---",
    f"Miller poles (rad/s): wp1={wp1_m_v:.4e}, wp2={wp2_m_v:.4e}, wp3={wp3_m_v:.4e}",
    f"Exact poles  (rad/s): w_low={exact_w12[0]:.4e}, w_high={exact_w12[1]:.4e}, wp3={wp3_m_v:.4e}",
]

print("\n".join(lines))
