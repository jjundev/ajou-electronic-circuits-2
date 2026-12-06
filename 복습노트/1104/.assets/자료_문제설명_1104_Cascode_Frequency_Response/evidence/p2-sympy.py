import sympy as sp

s = sp.symbols('s')
w = sp.symbols('w', positive=True, real=True)
RB, rpi, Cpi, Cmu, gm, beta0 = sp.symbols('R_B r_pi C_pi C_mu g_m beta_0', positive=True, real=True)
Vt, VB = sp.symbols('V_t V_B')

# Small-signal model of emitter follower (Fig 11.90) with V_A = oo (r_O = oo)
# V_in = 0 (AC ground), Collector at V_CC (AC ground), Emitter at V_t.
# C_mu connects Base to Collector (AC ground), R_B connects Base to V_in (AC ground).
ZB = 1 / (1 / RB + s * Cmu)
Zpi = 1 / (1 / rpi + s * Cpi)

# KCL at Base node B:
# VB / ZB + (VB - Vt) / Zpi = 0
kcl_B = sp.Eq(VB / ZB + (VB - Vt) / Zpi, 0)
VB_sol = sp.solve(kcl_B, VB)[0]
Vpi_sol = sp.simplify(VB_sol - Vt)

# KCL at Emitter node E (V_t):
# Test current I_t enters E; leaves via Zpi to B and via dependent source (-g_m * V_pi) to C
It_expr = sp.simplify((Vt - VB_sol) / Zpi - gm * Vpi_sol)
Zout = sp.simplify(Vt / It_expr)

# Verify compact form (ZB + Zpi) / (1 + gm * Zpi)
Zout_compact = sp.simplify((ZB + Zpi) / (1 + gm * Zpi))
assert sp.simplify(Zout - Zout_compact) == 0

# Verify factored rational polynomial form
Zout_expected = (RB + rpi + s * RB * rpi * (Cpi + Cmu)) / ((1 + s * RB * Cmu) * (1 + gm * rpi + s * rpi * Cpi))
diff_expected = sp.simplify(Zout - Zout_expected)
assert diff_expected == 0, f"Mismatch: {diff_expected}"

# Substitute beta_0 = g_m * r_pi
Zout_beta = sp.simplify(Zout.subs(gm * rpi, beta0))

# Poles, zero, limits
wz = sp.simplify(sp.solve(sp.numer(Zout_expected), s)[0] * (-1))
# Factored poles from denominator
wp1 = 1 / (RB * Cmu)
wp2 = (1 + gm * rpi) / (rpi * Cpi)

Z_dc = sp.limit(Zout_expected, s, 0)
# High frequency limit: s * Zout(s) as s -> oo gives 1 / C_eq
inv_Ceq_limit = sp.simplify(sp.limit(s * Zout_expected, s, sp.oo))
Ceq_expected = (Cpi * Cmu) / (Cpi + Cmu)
assert sp.simplify(inv_Ceq_limit - 1 / Ceq_expected) == 0

# C_mu -> 0 check
Zout_no_Cmu = sp.simplify(Zout_expected.subs(Cmu, 0))

# Condition checks for pole/zero ordering:
# 1) wz < wp1 <=> RB * Cmu < rpi * Cpi
# 2) wp1 < wp2 <=> RB > rpi * Cpi / ((1 + gm*rpi) * Cmu)
# 3) wz < wp2 <=> RB > rpi * Cpi / (gm*rpi*Cpi + (1 + gm*rpi)*Cmu)

# Numerical evaluation across 4 regimes (gm=1/26 S ~ 38.46 mS, beta0=100 -> rpi=2.6 kOhm, Cpi=2 pF, Cmu=0.2 pF)
base_vals = {gm: 1/26.0, rpi: 2600.0, Cpi: 2e-12, Cmu: 0.2e-12}
# Thresholds:
# RB_min_ind ~ rpi*Cpi / (gm*rpi*Cpi + (1+gm*rpi)*Cmu) = 2600*2e-12 / (100*2e-12 + 101*0.2e-12) ~ 23.6 Ohm
# RB_cross_p1p2 = rpi*Cpi / ((1+gm*rpi)*Cmu) = 2600*2e-12 / (101*0.2e-12) ~ 257.4 Ohm
# RB_max_ind = rpi*Cpi / Cmu = 2600 * 10 = 26 kOhm
regimes = [
    ("Regime A (RB < ~1/gm): RB=10 Ohm (wp2 < wz < wp1)", 10.0),
    ("Regime B1 (1/gm < RB < (1/gm)*(Cpi/Cmu)): RB=100 Ohm (wz < wp2 < wp1)", 100.0),
    ("Regime B2 ((1/gm)*(Cpi/Cmu) < RB < rpi*(Cpi/Cmu)): RB=2000 Ohm (wz < wp1 < wp2)", 2000.0),
    ("Regime C (RB > rpi*(Cpi/Cmu)): RB=50000 Ohm (wp1 < wz < wp2)", 50000.0),
]

regime_lines = []
for label, rb_val in regimes:
    subs_r = {**base_vals, RB: rb_val}
    wz_v = float(wz.subs(subs_r))
    wp1_v = float(wp1.subs(subs_r))
    wp2_v = float(wp2.subs(subs_r))
    z0_v = float(Z_dc.subs(subs_r))
    # Evaluate |Zout(jw)| at key geometric-mean points
    freqs = sorted([wz_v, wp1_v, wp2_v])
    test_w = [freqs[0]*0.01, (freqs[0]*freqs[1])**0.5, (freqs[1]*freqs[2])**0.5, freqs[2]*100.0]
    mags = [abs(complex(Zout_expected.subs({**subs_r, s: 1j*wv}))) for wv in test_w]
    regime_lines.append(
        f"  {label}:\n"
        f"    wz={wz_v:.3e}, wp1={wp1_v:.3e}, wp2={wp2_v:.3e} rad/s\n"
        f"    Z(0)={z0_v:.2f} Ohm; |Z| at [0.01*w1, sqrt(w1*w2), sqrt(w2*w3), 100*w3] = "
        + ", ".join(f"{m:.2f}" for m in mags)
    )

lines = [
    "=== P2 (P11.48) Output Impedance of Emitter Follower with C_mu ===",
    f"Z_B(s) = {sp.factor(ZB)}",
    f"Z_pi(s) = {sp.factor(Zpi)}",
    f"Z_out(s) = {Zout_expected}",
    f"Symbolic verification diff = {diff_expected}",
    f"DC limit Z_out(0) = {Z_dc} = (R_B + r_pi) / (1 + beta_0)",
    f"Zero omega_z = {wz} = 1 / ((R_B || r_pi)*(C_pi + C_mu))",
    f"Pole 1 omega_p1 = {wp1}",
    f"Pole 2 omega_p2 = {wp2} = (1 + beta_0)/(r_pi * C_pi) ~= g_m / C_pi",
    f"HF limit: lim_{'{s->oo}'} s * Z_out(s) = {inv_Ceq_limit} => Z_out(s) ~ 1 / (s * C_eq), C_eq = (C_pi*C_mu)/(C_pi+C_mu)",
    f"Special case C_mu = 0: Z_out(s) = {Zout_no_Cmu}",
    "--- Numerical Regime Verification (gm=38.46mS, rpi=2.6k, Cpi=2pF, Cmu=0.2pF) ---",
    *regime_lines,
]

print("\n".join(lines))
