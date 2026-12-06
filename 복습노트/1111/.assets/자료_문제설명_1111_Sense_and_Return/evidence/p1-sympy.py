import sympy as sp

A1, K, L = sp.symbols('A1 K L', positive=True, real=True)
dA1, delta = sp.symbols('dA1 delta', real=True)

# Eq. (12.2): H = Y/X = A1 / (1 + K*A1), loop gain L = K*A1
H = A1 / (1 + K * A1)

# 1. First-order differential sensitivity (desensitization formula)
dH_dA1 = sp.diff(H, A1)
S_rel = sp.simplify((dH_dA1 * A1 / H).subs(K * A1, L))
print("=== P1 (P12.07) Independent Verification ===")
print(f"Closed-loop gain H = {H}")
print(f"Normalized sensitivity (dH/H) / (dA1/A1) = {S_rel}")

# Condition: |(dH/H)| < 0.01 when |dA1/A1| = 0.20
L_min_diff = sp.solve(sp.Eq(sp.Rational(20, 100) * S_rel, sp.Rational(1, 100)), L)[0]
print(f"[Method 1: Linear sensitivity formula] 0.20 / (1 + L) < 0.01 => L > {L_min_diff}")

# 2. Exact finite change analysis: A1' = (1 + delta) * A1
H_new = ((1 + delta) * A1) / (1 + K * (1 + delta) * A1)
rel_change_exact = sp.simplify(((H_new - H) / H).subs(K * A1, L))
print(f"Exact relative change (H_new - H)/H = {rel_change_exact}")

# Case +20% (delta = +0.2)
rel_plus = rel_change_exact.subs(delta, sp.Rational(1, 5))
L_min_plus = sp.solve(sp.Eq(rel_plus, sp.Rational(1, 100)), L)[0]
print(f"[Method 2a: Exact +20% increase] rel_change = {rel_plus} < 0.01 => L > {L_min_plus} ({float(L_min_plus):.6f})")

# Case -20% (delta = -0.2)
rel_minus = rel_change_exact.subs(delta, -sp.Rational(1, 5))
L_min_minus = sp.solve(sp.Eq(-rel_minus, sp.Rational(1, 100)), L)[0]
print(f"[Method 2b: Exact -20% decrease] |rel_change| = {-rel_minus} < 0.01 => L > {L_min_minus} ({float(L_min_minus):.6f})")

# Numerical sanity checks
print("\n--- Numerical sanity check ---")
for L_val in [15.84, 19.0, 19.01, 23.75, 23.76]:
    c_plus = float(rel_plus.subs(L, L_val)) * 100
    c_minus = float(rel_minus.subs(L, L_val)) * 100
    c_diff = float((sp.Rational(20, 100) / (1 + L)).subs(L, L_val)) * 100
    print(f"L={L_val:6.2f}: diff_approx={c_diff:.4f}%, exact(+20%)={c_plus:+.4f}%, exact(-20%)={c_minus:+.4f}%")
