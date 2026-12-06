import sympy as sp

muCox, WL, ID, lam = sp.symbols('muCox WL ID lam', positive=True, real=True)
K, L = sp.symbols('K L', positive=True, real=True)
u, v = sp.symbols('u v', positive=True, real=True)  # scaling factors for muCox and lam

# Common-source stage with ideal current source load (constant ID):
# gm = sqrt(2 * muCox * WL * ID), rO = 1 / (lam * ID)
gm = sp.sqrt(2 * muCox * WL * ID)
rO = 1 / (lam * ID)
A1 = sp.simplify(gm * rO)

print("=== P2 (P12.08) Independent Verification ===")
print(f"gm = {gm}")
print(f"rO = {rO}")
print(f"Open-loop gain magnitude A1 = gm * rO = {A1}")

# 1. First-order differential sensitivity
S_mu = sp.simplify(sp.diff(A1, muCox) * muCox / A1)
S_lam = sp.simplify(sp.diff(A1, lam) * lam / A1)
print(f"Sensitivity of A1 to muCox: {S_mu}")
print(f"Sensitivity of A1 to lam:   {S_lam}")

# Worst-case |dA1/A1| for +-10% in muCox and +-20% in lam
dA1_rel_diff = abs(S_mu) * sp.Rational(10, 100) + abs(S_lam) * sp.Rational(20, 100)
print(f"First-order worst-case |dA1/A1| = {dA1_rel_diff} ({float(dA1_rel_diff)*100:.2f}%)")

# Closed-loop relative variation = (1 / (1 + L)) * (dA1 / A1) < 5%
L_min_diff = sp.solve(sp.Eq(dA1_rel_diff / (1 + L), sp.Rational(5, 100)), L)[0]
print(f"[Method 1: First-order desensitization] {float(dA1_rel_diff)*100:.2f}% / (1 + L) < 5% => L > {L_min_diff}")

# 2. Exact finite variation analysis across corners
# A1(u, v) / A1(1, 1) = sqrt(u) / v
r_ratio = sp.sqrt(u) / v
H0 = 1 / (1 + L)          # normalized by A1_0
H_var = r_ratio / (1 + r_ratio * L)
rel_CL_exact = sp.simplify((H_var - H0) / H0)
print(f"\nExact relative CL change for r = A1'/A1 = sqrt(u)/v: {rel_CL_exact}")

corners = [
    ("u=1.1 (+10%), v=0.8 (-20%) [max A1]", sp.Rational(11, 10), sp.Rational(8, 10)),
    ("u=0.9 (-10%), v=1.2 (+20%) [min A1]", sp.Rational(9, 10), sp.Rational(12, 10)),
    ("u=1.1 (+10%), v=1.2 (+20%)", sp.Rational(11, 10), sp.Rational(12, 10)),
    ("u=0.9 (-10%), v=0.8 (-20%)", sp.Rational(9, 10), sp.Rational(8, 10)),
]

for label, u_val, v_val in corners:
    r_val = sp.simplify(r_ratio.subs({u: u_val, v: v_val}))
    expr = sp.simplify(rel_CL_exact.subs({u: u_val, v: v_val}))
    L_req = sp.solve(sp.Eq(sp.Abs(expr), sp.Rational(5, 100)), L)
    # Solve analytically for > 0
    if float(r_val) > 1:
        L_bound = sp.simplify(sp.solve(sp.Eq(expr, sp.Rational(5, 100)), L)[0])
    else:
        L_bound = sp.simplify(sp.solve(sp.Eq(-expr, sp.Rational(5, 100)), L)[0])
    print(f"Corner {label}:")
    print(f"  r = A1'/A1 = {r_val} = {float(r_val):.6f} ({(float(r_val)-1)*100:+.4f}%)")
    print(f"  Exact |dH/H| < 5% requires L > {L_bound} = {float(L_bound):.6f}")

# Check numerical verification at L=4 and L=4.04
print("\n--- Numerical corner check ---")
for L_val in [4.0, 4.034]:
    for label, u_val, v_val in corners[:2]:
        val = float(rel_CL_exact.subs({u: u_val, v: v_val, L: L_val})) * 100
        print(f"L={L_val:.3f}, {label}: exact CL change = {val:+.4f}%")
