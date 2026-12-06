import sympy as sp

def main():
    s = sp.symbols('s')
    R1, R2, C1, C2 = sp.symbols('R1 R2 C1 C2', positive=True)
    A0 = sp.symbols('A0', positive=True)

    # Passive filter Fig 15.17(a)
    H_pas = (R2 / (R1 + R2)) * (1 + s * R1 * C1) / (1 + s * (R1 * R2 / (R1 + R2)) * (C1 + C2))
    sz_pas = -1 / (R1 * C1)
    sp_pas = -(R1 + R2) / (R1 * R2 * (C1 + C2))

    # Active filter Fig 15.18(a) (ideal)
    H_act = -(R2 / R1) * (1 + s * R1 * C1) / (1 + s * R2 * C2)
    sz_act = -1 / (R1 * C1)
    sp_act = -1 / (R2 * C2)

    # Finite-A0 active filter
    Y1 = 1 / R1 + s * C1
    Y2 = 1 / R2 + s * C2
    H_act_fin = sp.simplify(-Y1 / (Y2 + (Y1 + Y2) / A0))

    # Solve pole == zero for both circuits
    cond_pas = sp.solve(sp.Eq(sz_pas, sp_pas), C2)[0]
    cond_act = sp.solve(sp.Eq(sz_act, sp_act), C2)[0]
    assert sp.simplify(cond_pas - R1 * C1 / R2) == 0
    assert sp.simplify(cond_act - R1 * C1 / R2) == 0

    # Substitute C2 = R1 * C1 / R2 into both transfer functions
    H_pas_matched = sp.simplify(H_pas.subs(C2, cond_pas))
    H_act_matched = sp.simplify(H_act.subs(C2, cond_act))
    H_act_fin_matched = sp.simplify(H_act_fin.subs(C2, cond_act))

    # Check independence of s (derivative w.r.t. s is zero)
    assert sp.diff(H_pas_matched, s) == 0
    assert sp.diff(H_act_matched, s) == 0
    assert sp.diff(H_act_fin_matched, s) == 0

    # Also express in terms of C1, C2 by substituting R2 = R1 * C1 / C2
    H_pas_cap = sp.simplify(H_pas_matched.subs(R2, R1 * C1 / C2).subs(C2, cond_pas))
    H_pas_by_C = sp.simplify(H_pas.subs(R2, R1 * C1 / C2))
    H_act_by_C = sp.simplify(H_act.subs(R2, R1 * C1 / C2))
    assert sp.simplify(H_pas_by_C - C1 / (C1 + C2)) == 0
    assert sp.simplify(H_act_by_C + C1 / C2) == 0

    # Relation between passive and active magnitudes when matched
    G = sp.Abs(H_act_matched)  # R2 / R1
    assert sp.simplify(H_pas_matched - G / (1 + G)) == 0

    # Numerical example: R1=1k, R2=4k, C1=4nF, C2=1nF -> R1*C1 = R2*C2 = 4us
    ex = {R1: 1000, R2: 4000, C1: 4e-9, C2: 1e-9}
    val_pas = [sp.N(H_pas.subs(ex).subs(s, 1j * wv)) for wv in [1, 1e5, 1e9]]
    val_act = [sp.N(H_act.subs(ex).subs(s, 1j * wv)) for wv in [1, 1e5, 1e9]]

    print("=== P3 (P15.09 / Pole-Zero Coincidence Comparison) ===")
    print(f"Passive pole=zero condition : C2 = {cond_pas}  <=>  R1*C1 = R2*C2")
    print(f"Active  pole=zero condition : C2 = {cond_act}  <=>  R1*C1 = R2*C2")
    print(f"Matched H_passive(s)        = {H_pas_matched} = {H_pas_by_C}  (always in (0, 1), 0 deg, attenuator)")
    print(f"Matched H_active(s) [ideal] = {H_act_matched} = {H_act_by_C}  (180 deg inverting, can amplify if R2>R1 / C1>C2)")
    print(f"Matched H_active(s) [finA0] = {H_act_fin_matched}  (still frequency-independent if A0 is constant)")
    print(f"Relation: H_passive = |H_active| / (1 + |H_active|)")
    print(f"Example (R1=1k, R2=4k, C1=4nF, C2=1nF):")
    print(f"  H_passive(j*w) at w=[1, 1e5, 1e9] = {val_pas}")
    print(f"  H_active(j*w)  at w=[1, 1e5, 1e9] = {val_act}")

if __name__ == "__main__":
    main()
