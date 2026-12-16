#!/usr/bin/env python3
"""Independent SymPy verification for Final Mock v1 Q6(1) (Ch 11, P11.26: MOSFET f_T with C_GD included)."""
import sympy as sp

w, gm, Cgs, Cgd, mu, Cox, W, L, Vov = sp.symbols(
    'omega g_m C_GS C_GD mu_n C_ox W L V_ov', positive=True
)
s = sp.I * w

# Drain AC grounded (v_d = 0), gate voltage v_gs = 1:
# i_in = s*(Cgs + Cgd)
# i_out (into drain from AC ground, standard downward drain current) = gm - s*Cgd
i_in = s * (Cgs + Cgd)
i_out = gm - s * Cgd
mag_sq = sp.simplify(sp.expand(sp.Abs(i_out / i_in)**2))

# Solve |i_out/i_in|^2 = 1 for omega > 0
wT_sols = sp.solve(sp.Eq(mag_sq, 1), w)
wT_exact = sp.simplify([sol for sol in wT_sols if sol.subs({gm: 1, Cgs: 2, Cgd: 1}) > 0][0])
wT_expected = gm / sp.sqrt(Cgs * (Cgs + 2 * Cgd))
assert sp.simplify(wT_exact - wT_expected) == 0
print(f"Exact w_T (with C_GD) = {wT_exact}  [PASS]")

# Check C_GD -> 0 limit
wT_no_Cgd = sp.simplify(wT_exact.subs(Cgd, 0))
assert sp.simplify(wT_no_Cgd - gm / Cgs) == 0

# Substitute saturation gm and Cgs = (2/3)*W*L*Cox
wT_phys = sp.simplify(wT_no_Cgd.subs({gm: mu * Cox * (W / L) * Vov, Cgs: sp.Rational(2, 3) * W * L * Cox}))
wT_phys_exp = sp.Rational(3, 2) * mu * Vov / L**2
assert sp.simplify(wT_phys - wT_phys_exp) == 0
print(f"Limit C_GD<<C_GS w_T  = {wT_phys}  [PASS]")

# Compare naive formula gm/(Cgs+Cgd) vs exact when Cgd = 0.2*Cgs
naive_ratio = float((gm / (Cgs + Cgd) / (gm / Cgs)).subs({Cgs: 1, Cgd: sp.Rational(1, 5)}))
exact_ratio = float((wT_exact / (gm / Cgs)).subs({Cgs: 1, Cgd: sp.Rational(1, 5)}))
print(f"At C_GD=0.2*C_GS: exact/ideal = {exact_ratio:.4f}, naive/(ideal) = {naive_ratio:.4f}")
print("Q6 ALL CHECKS PASSED")
